# Graph Report - .  (2026-07-15)

## Corpus Check
- Large corpus: 155 files · ~1,421,324 words. Semantic extraction will be expensive (many Claude tokens). Consider running on a subfolder.

## Summary
- 517 nodes · 750 edges · 41 communities (36 shown, 5 thin omitted)
- Extraction: 88% EXTRACTED · 12% INFERRED · 0% AMBIGUOUS · INFERRED: 92 edges (avg confidence: 0.75)
- Token cost: 249,867 input · 27,761 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Evaluator Core & Conversation|Evaluator Core & Conversation]]
- [[_COMMUNITY_Test Suite Model|Test Suite Model]]
- [[_COMMUNITY_Plan Runner & Lambda Handlers|Plan Runner & Lambda Handlers]]
- [[_COMMUNITY_Target Interfaces|Target Interfaces]]
- [[_COMMUNITY_Project Docs & Governance|Project Docs & Governance]]
- [[_COMMUNITY_CLI & Bedrock Requests|CLI & Bedrock Requests]]
- [[_COMMUNITY_AWS Utils & Dynamic Imports|AWS Utils & Dynamic Imports]]
- [[_COMMUNITY_Canonical Evaluator|Canonical Evaluator]]
- [[_COMMUNITY_Target Documentation|Target Documentation]]
- [[_COMMUNITY_Step Functions Deployment Flow|Step Functions Deployment Flow]]
- [[_COMMUNITY_SageMaker Endpoint Target|SageMaker Endpoint Target]]
- [[_COMMUNITY_Streamlit Sample App|Streamlit Sample App]]
- [[_COMMUNITY_Evaluator Conversation Loop|Evaluator Conversation Loop]]
- [[_COMMUNITY_CICD Pipeline Concept|CI/CD Pipeline Concept]]
- [[_COMMUNITY_CDK Stack|CDK Stack]]
- [[_COMMUNITY_Bedrock Agent Target|Bedrock Agent Target]]
- [[_COMMUNITY_Bedrock Flow Target|Bedrock Flow Target]]
- [[_COMMUNITY_Bedrock Knowledge Base Target|Bedrock Knowledge Base Target]]
- [[_COMMUNITY_Plan Tests|Plan Tests]]
- [[_COMMUNITY_Trace Tests|Trace Tests]]
- [[_COMMUNITY_Test Suite Tests|Test Suite Tests]]
- [[_COMMUNITY_API Reference Pages|API Reference Pages]]
- [[_COMMUNITY_Model Configs|Model Configs]]
- [[_COMMUNITY_PyPI Workflow|PyPI Workflow]]

## God Nodes (most connected - your core abstractions)
1. `Test` - 20 edges
2. `BaseEvaluator` - 18 edges
3. `CanonicalEvaluator` - 17 edges
4. `BedrockModelConfig` - 14 edges
5. `Plan` - 14 edges
6. `TestCanonical` - 14 edges
7. `TestResult` - 13 edges
8. `Trace` - 13 edges
9. `BedrockRequestHandler` - 12 edges
10. `Conversation` - 11 edges

## Surprising Connections (you probably didn't know these)
- `model_config_anthropic()` --calls--> `BedrockModelConfig`  [INFERRED]
  tests/src/agenteval/evaluators/bedrock_request/test_bedrock_request_handler.py → src/agenteval/evaluators/model_config/bedrock_model_config.py
- `model_config_meta()` --calls--> `BedrockModelConfig`  [INFERRED]
  tests/src/agenteval/evaluators/bedrock_request/test_bedrock_request_handler.py → src/agenteval/evaluators/model_config/bedrock_model_config.py
- `TestEvaluatorFactory` --uses--> `BedrockModelConfig`  [INFERRED]
  tests/src/agenteval/evaluators/test_evaluator_factory.py → src/agenteval/evaluators/model_config/bedrock_model_config.py
- `test_run_tests_failed()` --indirect_call--> `TestFailureError`  [INFERRED]
  tests/src/agenteval/test_cli.py → src/agenteval/plan/exceptions.py
- `test_create_markdown_summary_writes_file()` --calls--> `Test`  [INFERRED]
  tests/src/agenteval/test_summary.py → src/agenteval/test/test.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Documentation Publishing Pipeline** — mkdocs_config, github_workflows_docs_publish_workflow, docs_overrides_main_announce_override, docs_index_home [EXTRACTED 1.00]
- **Lint, Test, and Security Quality Gates (flake8/black/isort/pytest/bandit/pip-audit)** — github_workflows_ci_workflow, requirements_dev_tools, contributing_guidelines, claude_project_guide [EXTRACTED 1.00]
- **Docker Build, Test, and Distribution Flow** — dockerfile_multistage, dockerignore_file, github_workflows_ci_workflow, docs_installation_guide, readme_overview [EXTRACTED 1.00]
- **Built-in Target Catalog** — docs_targets_index_target_concept, docs_targets_bedrock_agents_bedrock_agent_target, docs_targets_bedrock_flows_bedrock_flow_target, docs_targets_bedrock_knowledge_bases_bedrock_knowledge_base_target, docs_targets_q_business_q_business_target, docs_targets_sagemaker_endpoints_sagemaker_endpoint_target, docs_targets_lex_v2_lex_v2_target [EXTRACTED 1.00]
- **Evaluator-LLM Comparison Matrix** — samples_test_plan_templates_bedrock_agent_target_vary_eval_llm_example_eval_yml_specs_agenteval_default_claude_3_spec, samples_test_plan_templates_bedrock_agent_target_vary_eval_llm_example_eval_yml_specs_agenteval_default_claude_3_5_spec, samples_test_plan_templates_bedrock_agent_target_vary_eval_llm_example_eval_yml_specs_agenteval_default_claude_3_7_spec, samples_test_plan_templates_bedrock_agent_target_vary_eval_llm_example_eval_yml_specs_agenteval_default_claude_haiku_3_5_spec, samples_test_plan_templates_bedrock_agent_target_vary_eval_llm_example_eval_yml_specs_agenteval_default_llama_3_3_spec, eval_yml_specs_vary_eval_llm_pattern [EXTRACTED 1.00]
- **Automated Bedrock Agent Evaluation Pipeline** — samples_aws_step_functions_deployment_readme_step_functions_deployment, docs_targets_custom_targets_agenteval_framework, docs_targets_bedrock_agents_bedrock_agent_target, samples_aws_step_functions_deployment_requirements_step_functions_deployment [EXTRACTED 1.00]

## Communities (41 total, 5 thin omitted)

### Community 0 - "Evaluator Core & Conversation"
Cohesion: 0.06
Nodes (20): Conversation, Captures the interaction between a user and an agent.      Attributes:, Initialize the conversation., Record a turn in the conversation.          Args:             user_message (s, BaseEvaluator, Run the evaluator within a trace context manager and run hooks         if provi, The `BaseEvaluator` abstract base class defines the common interface for evaluat, Conduct the test.          Returns:             TestResult (+12 more)

### Community 1 - "Test Suite Model"
Cohesion: 0.06
Nodes (13): BaseModel, A test case.      Attributes:         name: Name of the test.         steps:, A collection of tests to be executed.      Attributes:         tests: A list, Returns the number of tests in the test suite., Loads a `TestSuite` from a list of test configurations and an optional filter., TestSuite, Test, test_fixture() (+5 more)

### Community 2 - "Plan Runner & Lambda Handlers"
Cohesion: 0.06
Nodes (17): Exception, handler(), run(), calculate_pass_rate_metric(), Calculate the pass rate metric.      Args:         pass_count (int): The numb, An exception raised when one or more tests have failed., TestFailureError, log_run_end() (+9 more)

### Community 3 - "Target Interfaces"
Cohesion: 0.07
Nodes (18): ABC, BaseTarget, Defines the common interface for target classes., Invoke the target with a prompt.          Args:             prompt (str): The, Boto3Target, A target that can be interfaced with via the `boto3` library.      Attributes:, LexV2Target, Invoke the target with a prompt.          Args:             prompt(str): The (+10 more)

### Community 4 - "Project Docs & Governance"
Cohesion: 0.12
Nodes (35): Changelog (release history), Keep a Changelog 1.1.0, Semantic Versioning 2.0.0, CI/CD Integration Pattern (staging runtime validation), agenteval CLI (init / run), CanonicalEvaluator (sole evaluator implementation), CLAUDE.md Project Guide (architecture and conventions), Amazon Open Source Code of Conduct (+27 more)

### Community 5 - "CLI & Bedrock Requests"
Cohesion: 0.10
Nodes (20): Enum, ExitCode, init(), BedrockRequestHandler, Static class for building requests to and receiving requests from Bedrock depend, EvaluationCategories, Results, StrEnum (+12 more)

### Community 6 - "AWS Utils & Dynamic Imports"
Cohesion: 0.07
Nodes (11): BaseClient, Initialize the evaluator.          Args:             test (Test): The test ca, Initialize the AWS target.          Args:             boto3_service_name (str, create_boto3_client(), Create a `boto3` client.      Args:         boto3_service_name (str): The `bo, import_class(), Import a class from a module path and optionally validate     that it is a subc, _validate_module_name() (+3 more)

### Community 7 - "Canonical Evaluator"
Cohesion: 0.12
Nodes (8): CanonicalEvaluator, Conduct the test.          Returns:             TestResult, An evaluator based on the canoncial templates. Compatible with the model provide, Initialize the evaluator., EvaluatorFactory, A factory for creating instances of `BaseEvaluator` subclasses.      Attribute, Create an instance of the evaluator class specified in the configuration., TestEvaluatorFactory

### Community 8 - "Target Documentation"
Cohesion: 0.13
Nodes (22): BaseTarget (API Reference), TargetResponse (API Reference), Bedrock Agent Target, Bedrock Flow Target, Bedrock Knowledge Base Target, agenteval (Agent Evaluation framework), Custom Target (bring-your-own agent), Target (agent under test) (+14 more)

### Community 9 - "Step Functions Deployment Flow"
Cohesion: 0.16
Nodes (19): Agent Alias Map (Map State, Iteration #0), Bedrock Agent Deployment and Testing Workflow, Create Alias, Delete Alias, End, Evaluation Map (Map State, Iteration #9), Generate Map State, Get Status 1 (+11 more)

### Community 10 - "SageMaker Endpoint Target"
Cohesion: 0.14
Nodes (5): Invoke the target with a prompt.          Args:             prompt (str): The, A target encapsulating an Amazon SageMaker endpoint., Initialize the target.          Args:             endpoint_name (str): The na, SageMakerEndpointTarget, TestSageMakerEndpointTarget

### Community 11 - "Streamlit Sample App"
Cohesion: 0.16
Nodes (11): icon(), Shows an emoji as a Notion-style page icon., create_table(), delete_results(), get_conn(), get_results(), insert_result(), check_state() (+3 more)

### Community 12 - "Evaluator Conversation Loop"
Cohesion: 0.19
Nodes (16): All Steps Attempted? (decision), Evaluator-Agent Conversation Loop, End, Evaluate Conversation, All Expected Results Observed? (decision), Fail (verdict), Generate Initial Prompt, Generate User Response (+8 more)

### Community 13 - "CI/CD Pipeline Concept"
Cohesion: 0.20
Nodes (14): Agent Configuration (Instruction, System Prompt, Model ARN), Agent Evaluation Framework, BUILD Stage (Changes are built), Developers, CI/CD Pipeline, Fully Tested Agent Deployed to Production, Production Environment, PRODUCTION Stage (Change is deployed to production environment) (+6 more)

### Community 14 - "CDK Stack"
Cohesion: 0.19
Nodes (7): Architecture, Construct, Runtime, Layer, Construct, StepfunctionsStack, Stack

### Community 15 - "Bedrock Agent Target"
Cohesion: 0.17
Nodes (5): BedrockAgentTarget, A target encapsulating an Amazon Bedrock agent., Initialize the target.          Args:             bedrock_agent_id (str): The, Invoke the target with a prompt.          Args:             prompt (str): The, TestBedrockAgentTarget

### Community 16 - "Bedrock Flow Target"
Cohesion: 0.17
Nodes (5): BedrockFlowTarget, A target encapsulating an Amazon Bedrock Flow., Initialize the target.          Args:             bedrock_flow_id (str): The, Invoke the target with a prompt.          Args:             prompt (str): The, TestBedrockFlowTarget

### Community 17 - "Bedrock Knowledge Base Target"
Cohesion: 0.17
Nodes (5): BedrockKnowledgeBaseTarget, A target encapsulating an Amazon Bedrock knowledge base., Initialize the target.          Args:             knowledge_base_id (str): Th, Invoke the target with a prompt.          Args:             prompt (str): The, TestBedrockKnowledgebaseTarget

### Community 21 - "API Reference Pages"
Cohesion: 0.50
Nodes (4): Hook (API Reference), TestResult (API Reference), Test (API Reference), Trace (API Reference)

## Ambiguous Edges - Review These
- `TestResult (API Reference)` → `Trace (API Reference)`  [AMBIGUOUS]
  docs/reference/trace.md · relation: conceptually_related_to

## Knowledge Gaps
- **14 isolated node(s):** `Publish to PyPI Workflow`, `Code of Conduct`, `MkDocs Announcement Banner Override`, `.dockerignore (build context filter)`, `Keep a Changelog 1.1.0` (+9 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `TestResult (API Reference)` and `Trace (API Reference)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **Why does `Test` connect `Test Suite Model` to `Evaluator Core & Conversation`, `Plan Runner & Lambda Handlers`, `AWS Utils & Dynamic Imports`, `Canonical Evaluator`?**
  _High betweenness centrality (0.083) - this node is a cross-community bridge._
- **Why does `Plan` connect `Plan Runner & Lambda Handlers` to `Test Suite Model`, `CLI & Bedrock Requests`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Why does `TargetResponse` connect `Target Interfaces` to `Test Suite Model`, `SageMaker Endpoint Target`, `Bedrock Agent Target`, `Bedrock Flow Target`, `Bedrock Knowledge Base Target`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `Test` (e.g. with `BaseEvaluator` and `EvaluatorFactory`) actually correct?**
  _`Test` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Are the 5 inferred relationships involving `BaseEvaluator` (e.g. with `Conversation` and `BedrockModelConfig`) actually correct?**
  _`BaseEvaluator` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Are the 4 inferred relationships involving `CanonicalEvaluator` (e.g. with `BedrockRequestHandler` and `EvaluatorFactory`) actually correct?**
  _`CanonicalEvaluator` has 4 INFERRED edges - model-reasoned connections that need verification._