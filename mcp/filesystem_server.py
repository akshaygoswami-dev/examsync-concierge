import os
import sys
import json

def list_files(directory):
    try:
        return {"files": os.listdir(directory)}
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    print("MCP Server Started.")
    for line in sys.stdin:
        try:
            request = json.loads(line)
            if request.get("method") == "list":
                print(json.dumps(list_files(request["params"]["dir"])))
        except:
            pass