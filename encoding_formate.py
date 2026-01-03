import chardet


def detect_encoding_with_chardet(file_path):
    # 读取文件前1024字节（足够检测编码，避免大文件耗时）
    with open(file_path, "rb") as f:
        raw_data = f.read(1024)

    # 检测编码
    result = chardet.detect(raw_data)
    encoding = result["encoding"]
    confidence = result["confidence"]

    if not encoding:
        encoding = "utf-8"  # 兜底默认编码

    print(f"检测到编码：{encoding}，置信度：{confidence:.2f}")

    # 读取文件
    with open(file_path, "r", encoding=encoding, errors="ignore") as f:
        content = f.read()

    return content


# 调用
content = detect_encoding_with_chardet("auto_test_plan.csv")
