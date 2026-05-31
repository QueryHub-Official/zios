import sys
from ..client.core import TitanClient


class Commands:
    @staticmethod
    def run(args):
        client = TitanClient()
        if args.cmd == "get":
            r = client.get(args.url)
            out = r.text()
            if args.output:
                with open(args.output, "w") as f:
                    f.write(out)
            else:
                print(out)
        elif args.cmd == "post":
            data = {}
            if args.form:
                for k, v in args.form:
                    data[k] = v
            if args.json:
                import json
                r = client.post(args.url, json=json.loads(args.json))
            else:
                r = client.post(args.url, data=data)
            print(r.text())
        elif args.cmd == "download":
            path = client.download(args.url, args.output, resume=args.resume)
            print(f"Downloaded to {path}")
        else:
            print("Unknown command")
