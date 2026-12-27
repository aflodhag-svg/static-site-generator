import logging
import os
import shutil
from pathlib import Path

from split_delimiter import extract_title, markdown_to_html_node

logger = logging.getLogger(__name__)

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    source: str = "static"
    destination: str = "public"
    delete_and_copy(source, destination)
    generate_page("content/index.md", "template.html", "public/index.html")

def delete_and_copy(
    source: str | Path,
    destination: str | Path) -> None:
    if os.path.exists(source) is False:
        error: str = "invalid source path"
        raise ValueError(error)
    if os.path.isdir(destination):
           shutil.rmtree(destination)
    if os.path.exists(destination) is False:
        os.mkdir(destination)

    def _recursive_copying(
        src: str | Path,
        dst: str | Path) -> None:
            directory_list: list[str] = os.listdir(src)
            for item in directory_list:
                joined_item: str = os.path.join(src, item)
                if os.path.isdir(joined_item):
                    dst_directory: str = os.path.join(dst, item)
                    logger.info("Copying %s to %s", joined_item, dst)
                    os.mkdir(dst_directory)
                    _recursive_copying(joined_item, dst_directory)
                elif os.path.isfile(joined_item):
                    logger.info("Copying %s to %s", joined_item, dst)
                    shutil.copy(joined_item, dst)
    _recursive_copying(source, destination)



def generate_page(from_path: str | Path, template_path: str | Path, dest_path: str | Path) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}.")
    from_path_content: str = ""
    template_path_content: str = ""
    with (
        open(from_path, encoding="utf-8") as f,
        open(template_path, encoding="utf-8") as r,
    ):
        from_path_content = f.read()
        template_path_content = r.read()
    from_path_html = markdown_to_html_node(from_path_content).to_html()
    extracted_title: str = extract_title(from_path_content)
    updated_title: str = template_path_content.replace("{{ Title }}", extracted_title)
    updated_content: str = updated_title.replace("{{ Content }}", from_path_html)
    dir_name = os.path.dirname(dest_path)
    if dir_name:
       os.makedirs(dir_name, exist_ok = True)
    with open(dest_path, mode = "w", encoding="utf-8") as o:
        o.write(updated_content)


def generate_pages_recursive(
    dir_path_content: str | Path,
    template_path: str | Path,
    dest_dir_path: str | Path) -> None:
        pass





if __name__ == "__main__":
    main()
