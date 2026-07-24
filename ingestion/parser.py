import re


def parser_data(data):


    documents = []

    for path, methods in data["paths"].items():
        for method_name, method_data in methods.items():

            # Summary
            summary = method_data.get("summary") or method_data.get("operationId", "No title")

            # Description
            raw_description = method_data.get("description", "")
            description = re.sub(r"<.*?>", "", raw_description).strip()

            # Parameters
            parameters = method_data.get("parameters", [])

            # Section
            section = path.strip("/").split("/")[1]

            # Title
            title = f"{method_name.upper()} {path} - {summary}"

            # Build parameter text
            parameter_text = ""

            for parameter in parameters:
                name = parameter.get("name", "Unknown")
                required = parameter.get("required", False)
                param_description = parameter.get("description", "")

                parameter_text += f"- {name} "

                if required:
                    parameter_text += "(required): "
                else:
                    parameter_text += "(optional): "

                parameter_text += param_description + "\n"

            # Build readable content
            content = (
                f"Method: {method_name.upper()} {path}\n\n"
                f"Summary: {summary}\n\n"
                f"Description:\n{description}"
            )

            if parameter_text:
                content += f"\n\nParameters:\n{parameter_text}"

            if len(content)<50:
                continue

            # Final document
            document = {
                "url": path,
                "title": title,
                "section": section,
                "content": content,
                "doc_type": "api_reference"
            }

            documents.append(document)

    return documents