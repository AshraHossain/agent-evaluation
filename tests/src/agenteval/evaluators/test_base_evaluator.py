import json

import pytest

from agenteval.evaluators.model_config.preconfigured_model_configs import (
    DEFAULT_CLAUDE_3_MODEL_CONFIG,
)
from src.agenteval.evaluators import base_evaluator
from src.agenteval.test import Test, TestResult
from src.agenteval.utils import aws


class DummyEvaluator(base_evaluator.BaseEvaluator):
    def evaluate(self) -> TestResult:
        return TestResult(
            test_name=self.test.name,
            result="test result",
            reasoning="test reasoning",
            passed=True,
            conversation=self.conversation,
        )


@pytest.fixture
def test_fixture():
    return Test(
        name="my_test",
        steps=["step 1"],
        expected_results=["result 1"],
        initial_prompt="test prompt",
        max_turns=2,
    )


def create_evaluator(mocker, test_fixture, work_dir, **kwargs):
    mock_session = mocker.patch.object(aws.boto3, "Session")
    mocker.patch.object(mock_session.return_value, "client")

    return DummyEvaluator(
        test=test_fixture,
        target=mocker.MagicMock(),
        work_dir=str(work_dir),
        model_config=DEFAULT_CLAUDE_3_MODEL_CONFIG,
        aws_profile="test-profile",
        aws_region="us-west-2",
    )


class TestBaseEvaluator:
    def test_provisioned_throughput_arn_overrides_model_id(
        self, mocker, test_fixture, tmp_path
    ):
        mock_session = mocker.patch.object(aws.boto3, "Session")
        mocker.patch.object(mock_session.return_value, "client")

        arn = "arn:aws:bedrock:us-west-2:123456789012:provisioned-model/test"
        evaluator = DummyEvaluator(
            test=test_fixture,
            target=mocker.MagicMock(),
            work_dir=str(tmp_path),
            model_config=DEFAULT_CLAUDE_3_MODEL_CONFIG,
            provisioned_throughput_arn=arn,
        )

        assert evaluator.model_config.model_id == arn
        assert (
            evaluator.model_config.request_body
            == DEFAULT_CLAUDE_3_MODEL_CONFIG.request_body
        )

    def test_invoke_model_increments_token_counts(
        self, mocker, test_fixture, tmp_path
    ):
        evaluator = create_evaluator(mocker, test_fixture, tmp_path)

        mock_invoke = mocker.patch.object(
            evaluator.bedrock_runtime_client, "invoke_model"
        )
        mock_invoke.return_value = {
            "ResponseMetadata": {
                "HTTPHeaders": {
                    "x-amzn-bedrock-input-token-count": "7",
                    "x-amzn-bedrock-output-token-count": "11",
                }
            }
        }

        request_body = {"messages": []}
        response = evaluator.invoke_model(request_body=request_body)

        assert response == mock_invoke.return_value
        assert evaluator.input_token_count == 7
        assert evaluator.output_token_count == 11
        mock_invoke.assert_called_once_with(
            modelId=evaluator.model_config.model_id, body=json.dumps(request_body)
        )

    def test_invoke_model_missing_token_headers(self, mocker, test_fixture, tmp_path):
        evaluator = create_evaluator(mocker, test_fixture, tmp_path)

        mock_invoke = mocker.patch.object(
            evaluator.bedrock_runtime_client, "invoke_model"
        )
        mock_invoke.return_value = {"ResponseMetadata": {"HTTPHeaders": {}}}

        evaluator.invoke_model(request_body={})

        assert evaluator.input_token_count == 0
        assert evaluator.output_token_count == 0

    def test_run_without_hook_dumps_trace(self, mocker, test_fixture, tmp_path):
        evaluator = create_evaluator(mocker, test_fixture, tmp_path)

        result = evaluator.run()

        assert result.passed is True
        assert (tmp_path / "agenteval_traces" / "my_test.json").exists()

    def test_run_with_hook(self, mocker, test_fixture, tmp_path):
        test_fixture.hook = "my_module.my_hook.MyHook"
        evaluator = create_evaluator(mocker, test_fixture, tmp_path)

        mock_import_class = mocker.patch.object(base_evaluator, "import_class")
        mock_hook_cls = mock_import_class.return_value

        result = evaluator.run()

        assert result.passed is True
        mock_import_class.assert_called_once_with(
            "my_module.my_hook.MyHook", parent_class=base_evaluator.Hook
        )
        mock_hook_cls.pre_evaluate.assert_called_once_with(test_fixture, evaluator.trace)
        mock_hook_cls.post_evaluate.assert_called_once_with(
            test_fixture, result, evaluator.trace
        )
