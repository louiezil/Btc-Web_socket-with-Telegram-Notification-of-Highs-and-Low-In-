import logging


def logs():
    logging.basicConfig(
        filename="socket.log",
        level=logging.INFO,
        format="%(asctime)s -%(levelname)s - %(message)s ",
    )
