import os

# imported via the installed "agenteval" package so pydantic type validation in
# TestResult (which validates against agenteval.conversation.Conversation) passes
from agenteval.conversation import Conversation
from agenteval.test import Test, TestResult
from src.agenteval import summary


def test_create_markdown_summary(mocker):
    mock_get_template = mocker.patch.object(summary.jinja_env, "get_template")
    mock_render = mocker.patch.object(mock_get_template.return_value, "render")
    mock_calculate_pass_rate_metric = mocker.patch.object(
        summary, "calculate_pass_rate_metric"
    )
    mock_write_summary = mocker.patch.object(summary, "_write_summary")

    summary.create_markdown_summary("test-work-dir", 10, 10, [], [])

    mock_get_template.assert_called_once_with(
        f"{summary._TEMPLATE_ROOT}/{summary._TEMPLATE_FILE_NAME}"
    )
    mock_render.assert_called_once_with(
        tests=[],
        results=[],
        zip=zip,
        metrics={"pass_rate": mock_calculate_pass_rate_metric.return_value},
    )
    mock_write_summary.assert_called_once_with(
        os.path.join("test-work-dir", os.path.splitext(summary._TEMPLATE_FILE_NAME)[0]),
        mock_render.return_value,
    )


def test_create_markdown_summary_writes_file(tmp_path):
    conversation = Conversation()
    conversation.add_turn("hello agent", "hello user")

    tests = [
        Test(name="my_test", steps=["step 1"], expected_results=["result 1"], max_turns=2)
    ]
    results = [
        TestResult(
            test_name="my_test",
            result="test result",
            reasoning="test reasoning",
            passed=True,
            conversation=conversation,
        )
    ]

    summary.create_markdown_summary(str(tmp_path), 1, 1, tests, results)

    content = (tmp_path / "agenteval_summary.md").read_text(encoding="utf-8")
    assert "my_test" in content
    assert "hello agent" in content
