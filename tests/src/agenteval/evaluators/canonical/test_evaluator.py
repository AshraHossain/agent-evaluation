import io

import pytest

from agenteval.evaluators.model_config.preconfigured_model_configs import DEFAULT_CLAUDE_3_MODEL_CONFIG
from src.agenteval.evaluators.canonical import evaluator
from src.agenteval.utils import aws
from src.agenteval.test import Test


@pytest.fixture
def test_fixture():
    return Test(
        name="my_test",
        steps=["step 1", "step 2"],
        expected_results=["result 1"],
        initial_prompt="test prompt",
        max_turns=2,
    )


@pytest.fixture
def target_fixture(mocker):
    return mocker.MagicMock()


@pytest.fixture
def evaluator_fixture(mocker, test_fixture, target_fixture):
    mock_session = mocker.patch.object(aws.boto3, "Session")
    mocker.patch.object(mock_session.return_value, "client")

    fixture = evaluator.CanonicalEvaluator(
        aws_profile="test-profile",
        aws_region="us-west-2",
        endpoint_url=None,
        model_config=DEFAULT_CLAUDE_3_MODEL_CONFIG,
        test=test_fixture,
        target=target_fixture,
        work_dir="test_dir",
    )

    return fixture


class TestCanonical:
    @pytest.mark.parametrize(
        "xml_data,element_names,expected",
        [
            ("<response>test response</response>", ["response"], ("test response",)),
            ("<response>test response</response>", ["test1", "test2"], (None, None)),
            (
                "<response>test response</response>\n<thinking>test reasoning</thinking>",
                ["response", "thinking"],
                ("test response", "test reasoning"),
            ),
            (
                "<response>test response</response><thinking>test reasoning</thinking>",
                ["response", "thinking"],
                ("test response", "test reasoning"),
            ),
        ],
    )
    def test_extract_content_from_xml(
        self, evaluator_fixture, xml_data, element_names, expected
    ):
        result = evaluator_fixture._extract_content_from_xml(xml_data, element_names)
        assert expected == result

    def test_generate(self, mocker, evaluator_fixture):
        mock_invoke_model = mocker.patch.object(evaluator_fixture, "invoke_model")

        mock_invoke_model.return_value = {
            "body": io.BytesIO(
                b'{"content": [{"text": "<test_element_name>test output/test_element_name> <thinking>test reasoning</thinking>"}]}'
            )
        }

        mock_extract_content_from_xml = mocker.patch.object(
            evaluator_fixture, "_extract_content_from_xml"
        )
        mock_extract_content_from_xml.return_value = "test output", "test reasoning"

        request_body = evaluator_fixture.model_config.request_body
        request_body["system"] = "test system prompt"
        request_body["messages"][0]["content"][0]["text"] = "test prompt"

        result = evaluator_fixture._generate(
            "test system prompt", "test prompt", "test_element_name"
        )

        assert result == ("test output", "test reasoning")

        mock_invoke_model.assert_called_once_with(request_body=request_body)
        mock_extract_content_from_xml.assert_called_once_with(
            "<test_element_name>test output/test_element_name> <thinking>test reasoning</thinking>",
            ["test_element_name", "thinking"],
        )

    def test_run_single_turn_pass(self, mocker, evaluator_fixture):
        mocker.patch.object(evaluator_fixture, "_invoke_target")

        mock_generate_test_status = mocker.patch.object(
            evaluator_fixture, "_generate_test_status"
        )
        mock_generate_test_status.return_value = (
            evaluator.TestStatusCategories.ALL_STEPS_ATTEMPTED.value
        )

        mock_generate_evaluation = mocker.patch.object(
            evaluator_fixture, "_generate_evaluation"
        )
        mock_generate_evaluation.return_value = (
            evaluator.EvaluationCategories.ALL_EXPECTED_RESULTS_OBSERVED.value,
            "",
        )

        result = evaluator_fixture.evaluate()

        assert result.passed is True

    def test_run_single_turn_initial_prompt_pass(self, mocker, evaluator_fixture):
        evaluator_fixture.test.initial_prompt = None

        mock_generate_initial_prompt = mocker.patch.object(
            evaluator_fixture, "_generate_initial_prompt"
        )
        mock_generate_initial_prompt.return_value = "test generated prompt"

        mocker.patch.object(evaluator_fixture, "_invoke_target")

        mock_generate_test_status = mocker.patch.object(
            evaluator_fixture, "_generate_test_status"
        )
        mock_generate_test_status.return_value = (
            evaluator.TestStatusCategories.ALL_STEPS_ATTEMPTED.value
        )

        mock_generate_evaluation = mocker.patch.object(
            evaluator_fixture, "_generate_evaluation"
        )
        mock_generate_evaluation.return_value = (
            evaluator.EvaluationCategories.ALL_EXPECTED_RESULTS_OBSERVED.value,
            "",
        )

        result = evaluator_fixture.evaluate()

        assert result.passed is True
        assert mock_generate_initial_prompt.call_count == 1

    def test_run_multi_turn_pass(self, mocker, evaluator_fixture):
        mocker.patch.object(evaluator_fixture, "_invoke_target")

        mock_generate_user_response = mocker.patch.object(
            evaluator_fixture, "_generate_user_response"
        )
        mock_generate_user_response.return_value = "test user response"

        mock_generate_test_status = mocker.patch.object(
            evaluator_fixture, "_generate_test_status"
        )
        mock_generate_test_status.side_effect = [
            evaluator.TestStatusCategories.NOT_ALL_STEPS_ATTEMPTED.value,
            evaluator.TestStatusCategories.ALL_STEPS_ATTEMPTED.value,
        ]

        mock_generate_evaluation = mocker.patch.object(
            evaluator_fixture, "_generate_evaluation"
        )
        mock_generate_evaluation.return_value = (
            evaluator.EvaluationCategories.ALL_EXPECTED_RESULTS_OBSERVED.value,
            "",
        )

        result = evaluator_fixture.evaluate()

        assert result.passed is True
        assert mock_generate_test_status.call_count == 2
        assert mock_generate_user_response.call_count == 1

    def test_generate_initial_prompt(self, mocker, evaluator_fixture):
        mock_generate = mocker.patch.object(evaluator_fixture, "_generate")
        mock_generate.return_value = ("test initial prompt", "test reasoning")

        result = evaluator_fixture._generate_initial_prompt()

        assert result == "test initial prompt"
        assert mock_generate.call_args.kwargs["output_xml_element"] == "initial_prompt"

    def test_generate_user_response(self, mocker, evaluator_fixture):
        mock_generate = mocker.patch.object(evaluator_fixture, "_generate")
        mock_generate.return_value = ("test user response", "test reasoning")

        result = evaluator_fixture._generate_user_response()

        assert result == "test user response"
        assert mock_generate.call_args.kwargs["output_xml_element"] == "user_response"

    def test_generate_test_status(self, mocker, evaluator_fixture):
        mock_generate = mocker.patch.object(evaluator_fixture, "_generate")
        mock_generate.return_value = ("A", "test reasoning")

        result = evaluator_fixture._generate_test_status()

        assert result == "A"
        assert mock_generate.call_args.kwargs["output_xml_element"] == "category"

    def test_generate_evaluation(self, mocker, evaluator_fixture):
        mock_generate = mocker.patch.object(evaluator_fixture, "_generate")
        mock_generate.return_value = ("B", "test reasoning")

        result = evaluator_fixture._generate_evaluation()

        assert result == ("B", "test reasoning")
        assert mock_generate.call_args.kwargs["output_xml_element"] == "category"

    def test_invoke_target(self, mocker, evaluator_fixture, target_fixture):
        target_fixture.invoke.return_value = mocker.MagicMock(
            response="agent response", data={"key": "value"}
        )

        result = evaluator_fixture._invoke_target("user input")

        assert result == "agent response"
        target_fixture.invoke.assert_called_once_with("user input")

    def test_run_single_turn_fail(self, mocker, evaluator_fixture):
        mocker.patch.object(evaluator_fixture, "_invoke_target")

        mock_generate_test_status = mocker.patch.object(
            evaluator_fixture, "_generate_test_status"
        )
        mock_generate_test_status.return_value = (
            evaluator.TestStatusCategories.ALL_STEPS_ATTEMPTED.value
        )

        mock_generate_evaluation = mocker.patch.object(
            evaluator_fixture, "_generate_evaluation"
        )
        mock_generate_evaluation.return_value = (
            evaluator.EvaluationCategories.NOT_ALL_EXPECTED_RESULTS_OBSERVED.value,
            "test reasoning",
        )

        result = evaluator_fixture.evaluate()

        assert result.passed is False
        assert result.result == evaluator.Results.NOT_ALL_EXPECTED_RESULTS_OBSERVED.value

    def test_run_max_turns_exceeded(self, mocker, evaluator_fixture):
        mocker.patch.object(evaluator_fixture, "_invoke_target")

        mock_generate_test_status = mocker.patch.object(
            evaluator_fixture, "_generate_test_status"
        )
        mock_generate_test_status.side_effect = [
            evaluator.TestStatusCategories.NOT_ALL_STEPS_ATTEMPTED.value,
            evaluator.TestStatusCategories.NOT_ALL_STEPS_ATTEMPTED.value,
        ]

        mock_generate_user_response = mocker.patch.object(
            evaluator_fixture, "_generate_user_response"
        )
        mock_generate_user_response.return_value = "test user response"

        result = evaluator_fixture.evaluate()

        assert result.passed is False
        assert mock_generate_user_response.call_count == 1
