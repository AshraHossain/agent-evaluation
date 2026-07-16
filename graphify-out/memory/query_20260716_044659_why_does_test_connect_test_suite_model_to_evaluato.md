---
type: "query"
date: "2026-07-16T04:46:59.460729+00:00"
question: "Why does Test connect Test Suite Model to Evaluator Core, Plan Runner, AWS Utils, and Canonical Evaluator?"
contributor: "graphify"
source_nodes: ["Test", "TestSuite", "BaseEvaluator", "EvaluatorFactory", "Hook"]
---

# Q: Why does Test connect Test Suite Model to Evaluator Core, Plan Runner, AWS Utils, and Canonical Evaluator?

## Answer

Test (src/agenteval/test/test.py) is the framework's data contract: TestSuite._load_tests constructs it from the YAML plan (C1), EvaluatorFactory.create passes it into evaluators (C7), BaseEvaluator stores it and hands it to Hook.pre_evaluate/post_evaluate (C0), and create_markdown_summary receives the tests list for reporting (C2). One object flows through plan loading, evaluation, hooks, and reporting - so every subsystem touches it, making it the top god node and the highest-ripple schema in the codebase.

## Source Nodes

- Test
- TestSuite
- BaseEvaluator
- EvaluatorFactory
- Hook