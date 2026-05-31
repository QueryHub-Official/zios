import uuid
from typing import Dict, Tuple


class BodyBuilder:
    @staticmethod
    def form(data: Dict[str, str]) -> str:
        from urllib.parse import quote_plus
        return "&".join(f"{quote_plus(k)}={quote_plus(v)}" for k, v in data.items())

    @staticmethod
    def multipart(files: Dict[str, Tuple], fields: Dict[str, str]) -> Tuple[bytes, str]:
        boundary = uuid.uuid4().hex
        lines = []
        for k, v in fields.items():
            lines.append(f"--{boundary}")
            lines.append(f'Content-Disposition: form-data; name="{k}"')
            lines.append("")
            lines.append(v)
        for name, fileinfo in files.items():
            filename, content, mimetype = fileinfo
            lines.append(f"--{boundary}")
            lines.append(f'Content-Disposition: form-data; name="{name}"; filename="{filename}"')
            lines.append(f"Content-Type: {mimetype}")
            lines.append("")
            if isinstance(content, str):
                lines.append(content)
            else:
                lines.append(content.decode("latin1"))
        lines.append(f"--{boundary}--")
        body = "\r\n".join(lines).encode("utf-8")
        return body, f"multipart/form-data; boundary={boundary}"
