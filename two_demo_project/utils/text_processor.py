import re


class TextProcessor:
    def __init__(
        self,
        min_len=5,
        max_len=200,
        pattern=r"^[\u4e00-\u9fa5a-zA-Z\d,.!?，。！？]+$",
    ):
        self.min_len = min_len
        self.max_len = max_len
        self.pattern = pattern
        self.valid_count = 0
        self.invalid_count = 0

    # ===== 原有方法：保留，避免影响项目旧功能 =====

    def clean_text(self, text):
        return re.sub(r"\s+", "", text)

    def is_valid(self, text):
        cleaned = self.clean_text(text)
        return len(cleaned) >= self.min_len

    def validate_input(self, text):
        t = self.clean_text(text)

        if not t:
            return False, "文本不能为空"

        if len(t) < self.min_len:
            return False, f"文本字数不能少于{self.min_len}个"

        if len(t) > self.max_len:
            return False, f"文本字数不能多于{self.max_len}个"

        pattern = r"^[\u4e00-\u9fa5a-zA-Z\d,.!?，。！？]+$"
        result = re.fullmatch(pattern, t)

        if not result:
            return False, "文本包含非法字符"

        return True, ""

    # ===== Day14 新增方法 =====

    def _clean(self, text):
        clean = re.sub(r"\s+", "", text)
        return clean

    def _is_valid(self, text):
        text_is = self._clean(text)

        if not text_is:
            return False

        if not self.min_len <= len(text_is) <= self.max_len:
            return False

        if not re.fullmatch(self.pattern, text_is):
            return False

        return True

    def process_single(self, text):
        cleaned = self._clean(text)

        if self._is_valid(cleaned):
            self.valid_count += 1
            return True, cleaned
        else:
            self.invalid_count += 1
            return False, cleaned

    @property
    def rule(self):
        return f"{self.min_len}~{self.max_len}字"

    @property
    def stats(self):
        return {
            "有效": self.valid_count,
            "无效": self.invalid_count,
        }
