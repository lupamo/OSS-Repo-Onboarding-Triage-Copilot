"""python indexer.py repo"""
import ast, os, re, sqlite3, subprocess, sys
from pathlib import Path
import httpx

DB = os.getenv("INDEX_DB", "index.db")
STOP = set("a an the is are was where what how which who why does do it its in of to for and or on with this that recent issues issue prs pr touch handled".split())
DEFS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)

def first_line(n):
	return min([n.lineno] + [d.lineno for d in n.decotator_list])



