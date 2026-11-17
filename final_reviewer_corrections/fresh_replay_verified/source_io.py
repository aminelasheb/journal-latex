"""Original strict source-record decoding; no historic-model compatibility claim."""
import json
def parse_source_json(text):
 def pairs(items):
  result={}
  for key,value in items:
   if key in result:raise ValueError('Duplicate object key')
   result[key]=value
  return result
 return json.loads(text,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonstandard constant')))
