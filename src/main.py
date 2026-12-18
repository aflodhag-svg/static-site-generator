import logging
import os
import shutil

logger = logging.getLogger(__name__)

def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    source = "static"
    destination = "public"
    delete_and_copy(source, destination)

def delete_and_copy(
    source: str | os.PathLike[str],
    destination: str | os.PathLike[str]) -> None:
    if os.path.exists(source) is False:
        error = "invalid source path"
        raise ValueError(error)
    if os.path.isdir(destination):
           shutil.rmtree(destination)
    if os.path.exists(destination) is False:
        os.mkdir(destination)

    def _recursive_copying(
        src: str | os.PathLike[str],
        dst: str | os.PathLike[str]) -> None:
            directory_list = os.listdir(src)
            for item in directory_list:
                joined_item = os.path.join(src, item)
                if os.path.isdir(joined_item):
                    dst_directory = os.path.join(dst, item)
                    logger.info("Copying %s to %s", joined_item, dst)
                    os.mkdir(dst_directory)
                    _recursive_copying(joined_item, dst_directory)
                elif os.path.isfile(joined_item):
                    logger.info("Copying %s to %s", joined_item, dst)
                    shutil.copy(joined_item, dst)
    _recursive_copying(source, destination)

if __name__ == "__main__":
    main()
