import logging
import os
import shutil
import sys
from pathlib import Path

from split_delimiter import extract_title, markdown_to_html_node

logger = logging.getLogger(__name__)

# helper for replacing the content, title, and basepath references.
# since sys.argv is passed to the basepath from generate_page, arguments will cause problems.
def generate_page_helper(template: str, title: str, content: str, basepath: str = "/") -> str:
    base: str = basepath.strip("/")
    root_prefix: str = f"/{base}/" if base else "/"
    return (
        template
        .replace("{{ Title }}", title)
        .replace("{{ Content }}", content)
        .replace('href="/', f'href="{root_prefix}')
        .replace('src="/', f'src="{root_prefix}')
    )

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    source: str = "content"
    destination: str = "docs"
    template: str = "template.html"
    basepath = sys.argv[1] if len(sys.argv) > 1  else "/"
    delete_and_copy("static", "docs")
    generate_pages_recursive(source, template, destination, basepath)

#Assignment does not say to remove this function, but it's not longer in use.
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


# Generates a .html page from a .md file using the set template.
def generate_page(
    from_path: str | Path,
    template_path: str | Path,
    dest_path: str | Path,
    basepath: str = "/") -> None:

    print(f"Generating page from {from_path} to {dest_path} using {template_path}.")

    from_path_content: str = ""
    template_path_content: str = ""
    with (
        open(from_path, encoding="utf-8") as f,
        open(template_path, encoding="utf-8") as r,
    ):
        from_path_content = f.read()
        template_path_content = r.read()

    content = markdown_to_html_node(from_path_content).to_html()
    title: str = extract_title(from_path_content)
    all_replaced = (
        generate_page_helper(
        template_path_content,
        title,
        content,
        basepath)
        )

    dir_name = os.path.dirname(dest_path)
    if dir_name:
       os.makedirs(dir_name, exist_ok = True)
    with open(dest_path, mode = "w", encoding="utf-8") as o:
        o.write(all_replaced)


def generate_pages_recursive(
    dir_path_content: str,
    template_path: str,
    dest_dir_path: str,
    basepath: str = "/") -> None:
    directory_list: list[str] = os.listdir(dir_path_content)
    for item in directory_list:
        full_source_path: str = os.path.join(dir_path_content, item)
        full_dest_path: str = os.path.join(dest_dir_path, item)
        if os.path.isfile(full_source_path) and full_source_path.endswith(".md"):
                pathed_extension: Path = Path(full_dest_path)
                changed_extension: str = str(pathed_extension.with_suffix(".html"))
                logger.info("Changing and moving %s to %s", full_source_path, changed_extension)
                generate_page(full_source_path, template_path, changed_extension, basepath)
        if os.path.isdir(full_source_path):
            generate_pages_recursive(full_source_path, template_path, full_dest_path, basepath)

if __name__ == "__main__":
    main()
