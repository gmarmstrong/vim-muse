#!/usr/bin/env python3

import argparse
import os

from datamuse import datamuse

api = datamuse.Datamuse()
parser = argparse.ArgumentParser()
parser.add_argument("param")
parser.add_argument("words")
args = parser.parse_args()

payload = {args.param: args.words, "max": 10}
api_key = os.environ.get("DATAMUSE_API_KEY")
if api_key:
    payload["k"] = api_key
results = api.words(**payload)
result_list = []
for result in results:
    result_list.append(result["word"])
print(" ".join(result_list))
