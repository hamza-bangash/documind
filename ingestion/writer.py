import os
import json

def save_document(documents,output_dir):

    os.makedirs(output_dir,exist_ok=True)
    saved = 0
    for document in documents:

        file_name = document['title']

        file_name = file_name.strip().replace(" ","").strip("/").replace('/','_') + ".json"
        file_path = os.path.join(output_dir,file_name)

        with open(file_path,'w',encoding='utf-8') as f:
             json.dump(document, f, indent=4, ensure_ascii=False)

        saved += 1

    print(f"Saved {saved} documents.")
    print(f"Output directory: {output_dir}")



