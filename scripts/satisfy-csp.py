import base64
import re
from hashlib import sha256
from sys import argv
from os import getcwd

help_text = """
satisfy-csp.py

This script is meant to be used during Github Workflows for building the Cozypage Chromium extension.
It's purpose is to generate hashes of all inline scripts in the index.html and include them in the
\"integrity\" attribute of their corresponding script tags, without this the Chromium extension
does not work as intended.

Usage:
    python3 satisfy-csp.py path/of/index.html
"""

if len(argv) > 1:
    with open(argv[1], "r+") as file:
        print("Passed static page:", argv[1])
        index = file.read()

        src_scripts = re.findall(r"<script\ssrc=\"[^\"]+\"[^>]*>", index)
        for i in range(len(src_scripts)):
            script = re.findall(r"src=\"([^\"]+)\"", src_scripts[i])[0]
            print("Working on script:", script)
            with open(getcwd() + script) as script_file:
                read = script_file.read()
                digest = sha256(read.encode()).digest()
                hash = base64.b64encode(digest).decode()
                script_with_integrity = src_scripts[i].replace(">", f' integrity="sha256-{hash}">')
                index = index.replace(src_scripts[i], script_with_integrity)
                print("Added integrity:", script_with_integrity)

        # print("Finished working on src scripts, moving on to inline scripts.")
        # inline_scripts = re.findall(r"<script>.*?</script>", index)
        # for i in range(len(inline_scripts)):
        #     script = re.findall(r">(.*)<", inline_scripts[i])
        #     digest = sha256(script[0].encode()).digest()
        #     hash = base64.b64encode(digest).decode()
        #     print("Working on inline script", i)
        #     script_with_integrity = inline_scripts[i].replace("<script>", f'<script integrity="sha256-{hash}">')
        #     index = index.replace(inline_scripts[i], script_with_integrity)
        #     print("Added integrity to inline script", i)

        print("All work is done, overwriting file")
        file.seek(0)
        file.write(index)
        file.truncate()
else:
    print(help_text)
