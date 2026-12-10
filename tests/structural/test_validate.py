# SPDX-License-Identifier: GPL-3.0-only
# Copyright (c) 2026 Leandro Esposito, to the extent of rights held.
# For authorized public distribution; see root LICENSE and LICENSES/GPL-3.0-only.txt.
import unittest, copy
from validate import validate_tagged as tag, validate_audit as audit, pack, unpack

def seg(text='x',role='a',**extra):
    return dict(text=text,primary_role=role,secondary_roles=[],status='classified' if role else 'unmatched',protected=False,reason='criterion',**extra)
def doc(*ss,**extra):return dict(source=''.join(s['text'] for s in ss),segments=list(ss),**extra)
class Test(unittest.TestCase):
    def test_tag_unicode_crlf(self):self.assertEqual(tag('[[role:a]]è👩🏽‍🔬[[/role]]\r\n','è👩🏽‍🔬\r\n'),[{'start':0,'end':5,'role':'a'}])
    def test_plain_tag(self):self.assertEqual(tag('abc','abc'),[])
    def test_nested(self):self.assertRaises(ValueError,tag,'[[role:a]][[role:b]]x[[/role]][[/role]]','x')
    def test_orphan(self):self.assertRaises(ValueError,tag,'x[[/role]]','x')
    def test_unclosed(self):self.assertRaises(ValueError,tag,'[[role:a]]x','x')
    def test_bad_id(self):self.assertRaises(ValueError,tag,'[[role:è]]x[[/role]]','x')
    def test_unknown_id(self):self.assertRaises(ValueError,tag,'[[role:b]]x[[/role]]','x',['a'])
    def test_empty_span(self):self.assertRaises(ValueError,tag,'[[role:a]][[/role]]','')
    def test_literal_marker(self):self.assertRaises(ValueError,tag,'[[role:a]]','[[role:a]]')
    def test_changed_source(self):self.assertRaises(ValueError,tag,'[[role:a]]y[[/role]]','x')
    def test_audit_unicode(self):
        a=doc(seg('è\r\n','任意/💡'),seg(' ',None));self.assertEqual(audit(a,a['source']),a)
    def test_compact_roundtrip(self):
        a=doc(seg('x',local_override=True,primary_membership='unresolved',unresolved_roles=['a']),seg('y','b'),relations=[{'source':0,'target':1,'relation':'supports'}]);self.assertEqual(audit(pack(a),'xy'),a)
    def test_empty_source(self):self.assertEqual(audit(doc(),''),doc())
    def test_wrong_status(self):
        a=doc(seg());a['segments'][0]['status']='conflict';self.assertRaises(ValueError,audit,a,'x')
    def test_empty_segment(self):self.assertRaises(ValueError,audit,doc(seg('')),'')
    def test_unknown_audit_id(self):self.assertRaises(ValueError,audit,doc(seg()),'x',['b'])
    def test_audit_color(self):self.assertRaises(ValueError,audit,doc(seg(rendered_color='#123456')),'x')
    def test_protected(self):
        a=doc(seg('$x$',rendered_color=None));a['segments'][0]['protected']=True;self.assertEqual(audit(a,'$x$'),a)
    def test_bad_relation(self):self.assertRaises(ValueError,audit,doc(seg(),relations=[{'source':0,'target':1,'relation':'x'}]),'x')
    def test_rows_collision(self):self.assertRaises(ValueError,audit,{'rows':[['x','a',[],'classified',False,'r',{'text':'y'}]]},'x')
    def test_duplicate_secondary(self):
        a=doc(seg());a['segments'][0]['secondary_roles']=['b','b'];self.assertRaises(ValueError,audit,a,'x')
    def test_override_missing_membership(self):self.assertRaises(ValueError,audit,doc(seg(local_override=True)),'x')
    def test_primary_unresolved(self):self.assertRaises(ValueError,audit,doc(seg(unresolved_roles=['a'])),'x')
    def test_source_mismatch(self):self.assertRaises(ValueError,audit,doc(seg()),'y')
    def test_segment_mismatch(self):
        a=doc(seg());a['segments'][0]['text']='y';self.assertRaises(ValueError,audit,a,'x')
if __name__=='__main__':unittest.main(verbosity=2)
