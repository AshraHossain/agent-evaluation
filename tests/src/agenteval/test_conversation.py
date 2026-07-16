from src.agenteval.conversation import Conversation


def test_add_turn_and_iterate():
    conversation = Conversation()
    conversation.add_turn("hello agent", "hello user")

    assert conversation.turns == 1
    assert list(conversation) == [("USER", "hello agent"), ("AGENT", "hello user")]
