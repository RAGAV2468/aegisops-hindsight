import unittest
from types import SimpleNamespace as NS
from unittest.mock import Mock
from agent import IncidentAgent

class AgentTests(unittest.TestCase):
    def setUp(self):
        self.memory=Mock(); self.llm=Mock()
        self.memory.recall.return_value=NS(results=[NS(text='INC-101: cache eviction disabled')])
        self.llm.chat.completions.create.return_value=NS(choices=[NS(message=NS(content='Check cache eviction'))])
        self.agent=IncidentAgent(self.memory,self.llm,'demo','model')
    def test_baseline_no_recall(self):
        result=self.agent.analyze('OOMKilled',False)
        self.memory.recall.assert_not_called(); self.assertEqual(result['memories'],[])
    def test_recalled_evidence_sent_to_llm(self):
        self.llm.chat.completions.create.side_effect=[
            NS(choices=[NS(message=NS(content='{"accepted_ids":[1],"reason":"Matching failure signature"}'))]),
            NS(choices=[NS(message=NS(content='Check cache eviction'))]),
        ]
        result=self.agent.analyze('OOMKilled',True)
        self.assertIn('INC-101',result['memories'][0]); self.assertIn('INC-101',self.llm.chat.completions.create.call_args.kwargs['messages'][1]['content'])
        self.assertEqual(result['memory_audit']['accepted_count'],1)
    def test_feedback_retention(self):
        self.agent.learn('INC-101','OOMKilled','cache','eviction','resolved')
        self.assertIn('Observed outcome: resolved',self.memory.retain.call_args.kwargs['content'])
    def test_invalid_outcome(self):
        with self.assertRaises(ValueError): self.agent.learn('1','x','y','z','unknown')
        self.memory.retain.assert_not_called()
if __name__=='__main__': unittest.main()

