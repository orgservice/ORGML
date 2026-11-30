#!/usr/bin/env python3
from bot.helper.ext_utils.bot_utils import (
    EngineStatus,
    MirrorStatus,
    get_readable_file_size,
    get_readable_time,
)


class TelegramStatus:
    def __init__(self, obj, size, message, gid, status, upload_details):
        self.__obj = obj
        self.__size = size
        self.__gid = gid
        self.__status = status
        self.upload_details = upload_details
        self.message = message

    def processed_bytes(self):
        return get_readable_file_size(self.__obj.processed_bytes)

    def __total_size(self):
        # Upload size shrinks when files are skipped (MIN_LEECH_UPLOAD_SIZE)
        if self.__status == "up":
            return max(self.__size - getattr(self.__obj, "skipped_size", 0), 0)
        return self.__size

    def size(self):
        return get_readable_file_size(self.__total_size())

    def status(self):
        if self.__status == "up":
            return MirrorStatus.STATUS_UPLOADING
        return MirrorStatus.STATUS_DOWNLOADING

    def name(self):
        return self.__obj.name

    def progress(self):
        try:
            progress_raw = self.__obj.processed_bytes / self.__total_size() * 100
        except Exception:
            progress_raw = 0
        return f"{round(progress_raw, 2)}%"

    def speed(self):
        return f"{get_readable_file_size(self.__obj.speed)}/s"

    def eta(self):
        try:
            seconds = (self.__total_size() - self.__obj.processed_bytes) / self.__obj.speed
            return get_readable_time(seconds)
        except Exception:
            return "-"

    def gid(self) -> str:
        return self.__gid

    def download(self):
        return self.__obj

    def eng(self):
        if note := getattr(self.__obj, "engine_note", ""):
            return f"{EngineStatus().STATUS_TG} ({note})"
        return EngineStatus().STATUS_TG
