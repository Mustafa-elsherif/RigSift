import sys
import unittest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from rig import ROOT
from rig.assistant import ask
from rig.evidence import cycles


class Lab(unittest.IsolatedAsyncioTestCase):
    async def test_session(self):
        args=StdioServerParameters(command=sys.executable,args=[str(ROOT/'server.py')])
        async with stdio_client(args) as streams,ClientSession(*streams) as client:
            await client.initialize()
            methods={'inspect_cycle':dict(cycle=min(cycles())),'compare_models':dict(component='pump'),
                     'review_queue':dict(component='valve'),'ask_lab':dict(question='أداء الصمام')}
            tools=(await client.list_tools()).tools
            self.assertEqual(set(methods),{t.name for t in tools})
            self.assertTrue(all(t.annotations.readOnlyHint for t in tools))
            for k,params in methods.items():
                self.assertFalse((await client.call_tool(k,params)).isError)
            self.assertTrue((await client.call_tool('review_queue',dict(component='pump',limit=500))).isError)

    def test_ambiguity(self):
        for q in ['review valve pump','cycle 0','metrics','x'*200,'review pump 1']:
            with self.assertRaises(ValueError):
                ask(q)
        self.assertEqual(ask('مراجعة المضخة'),ask('review pump'))
