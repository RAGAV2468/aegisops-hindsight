import unittest
from types import SimpleNamespace as NS
from unittest.mock import Mock
from preflight import ReleaseAgent

class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.memory, self.llm = Mock(), Mock()
        self.memory.recall.return_value = NS(results=[NS(text='REL-101 rollback after cache serialization changed')])
        self.agent = ReleaseAgent(self.memory, self.llm, 'release-test', 'model')

    def test_relevant_release_is_supplied_to_briefing(self):
        self.llm.chat.completions.create.side_effect = [
            NS(choices=[NS(message=NS(content='{"accepted_ids":[1],"reason":"Matching cache change"}'))]),
            NS(choices=[NS(message=NS(content='Check rollback readiness'))]),
        ]
        result = self.agent.review('Checkout cache serialization rollout with rollback plan')
        self.assertEqual(result['audit']['accepted'], 1)
        self.assertIn('REL-101', self.llm.chat.completions.create.call_args.kwargs['messages'][1]['content'])

    def test_invalid_gate_excludes_history(self):
        self.llm.chat.completions.create.side_effect = [
            NS(choices=[NS(message=NS(content='not JSON'))]),
            NS(choices=[NS(message=NS(content='Hold and verify'))]),
        ]
        result = self.agent.review('Checkout cache serialization rollout with rollback plan')
        self.assertEqual(result['audit']['status'], 'validation_failed')
        self.assertEqual(result['accepted'], [])
        self.assertNotIn('REL-101', self.llm.chat.completions.create.call_args.kwargs['messages'][1]['content'])

    def test_outcome_is_labeled_and_retained(self):
        self.agent.record('REL-101','Synthetic cache rollout','Canary rolled back due to OOM','rolled back')
        self.assertIn('Outcome: rolled back', self.memory.retain.call_args.kwargs['content'])

if __name__ == '__main__': unittest.main()

