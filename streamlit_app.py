import streamlit as st
import json
import base64
import urllib.parse
import re
from datetime import datetime


# ==================== 工具函数定义 ====================

def json_formatter():
    """JSON格式化工具"""
    st.title("JSON 格式化工具")
    st.markdown("粘贴服务端返回的混乱JSON，点击按钮生成格式化字符串。")

    raw_json = st.text_area(
        "请输入原始JSON",
        placeholder='{"name":"张三","age":30,"hobbies":["coding","reading"]}',
        height=150,
    )

    if st.button("转换", type="primary"):
        if not raw_json.strip():
            st.warning("请输入JSON字符串")
        else:
            try:
                data = json.loads(raw_json)
                pretty = json.dumps(data, indent=2, ensure_ascii=False)
                st.success("转换成功")
                st.code(pretty, language="json")
            except json.JSONDecodeError as e:
                st.error(f"JSON解析失败: {e}")


def timestamp_converter():
    """时间戳转换工具"""
    st.title("时间戳转换工具")
    st.markdown("Unix时间戳与日期时间互转。")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("时间戳 → 日期时间")
        ts_input = st.text_input("输入Unix时间戳", placeholder="1700000000")
        ts_unit = st.radio("单位", ["秒", "毫秒"], key="ts_unit", horizontal=True)

        if st.button("转换", key="ts_to_date"):
            if ts_input.strip():
                try:
                    ts = int(ts_input.strip())
                    if ts_unit == "毫秒":
                        ts = ts / 1000
                    dt = datetime.fromtimestamp(ts)
                    st.success(dt.strftime("%Y-%m-%d %H:%M:%S"))
                except (ValueError, OSError):
                    st.error("无效的时间戳")

    with col2:
        st.subheader("日期时间 → 时间戳")
        dt_input = st.text_input("输入日期时间", placeholder="2023-11-15 08:00:00")
        if st.button("转换", key="date_to_ts"):
            if dt_input.strip():
                try:
                    dt = datetime.strptime(dt_input.strip(), "%Y-%m-%d %H:%M:%S")
                    ts = int(dt.timestamp())
                    st.success(f"秒: {ts}")
                    st.info(f"毫秒: {ts * 1000}")
                except ValueError:
                    st.error("格式错误，请使用: YYYY-MM-DD HH:MM:SS")


def base64_tool():
    """Base64编解码工具"""
    st.title("Base64 编解码工具")
    st.markdown("Base64编码与解码。")

    mode = st.radio("模式", ["编码 (Encode)", "解码 (Decode)"], horizontal=True)

    if mode == "编码 (Encode)":
        raw_text = st.text_area("输入原始文本", placeholder="Hello, World!", height=120)
        if st.button("编码", key="b64_encode"):
            if raw_text.strip():
                encoded = base64.b64encode(raw_text.encode("utf-8")).decode("utf-8")
                st.success("编码结果")
                st.code(encoded, language="text")
            else:
                st.warning("请输入文本")
    else:
        b64_text = st.text_area("输入Base64字符串", placeholder="SGVsbG8sIFdvcmxkIQ==", height=120)
        if st.button("解码", key="b64_decode"):
            if b64_text.strip():
                try:
                    decoded = base64.b64decode(b64_text.strip()).decode("utf-8")
                    st.success("解码结果")
                    st.code(decoded, language="text")
                except Exception:
                    st.error("无效的Base64字符串")


def url_tool():
    """URL编解码工具"""
    st.title("URL 编解码工具")
    st.markdown("URL编码与解码。")

    mode = st.radio("模式", ["编码 (Encode)", "解码 (Decode)"], horizontal=True, key="url_mode")

    if mode == "编码 (Encode)":
        raw_text = st.text_area("输入原始文本", placeholder="https://example.com?name=张三&age=30", height=120)
        if st.button("编码", key="url_encode"):
            if raw_text.strip():
                encoded = urllib.parse.quote(raw_text.strip(), safe="")
                st.success("编码结果")
                st.code(encoded, language="text")
            else:
                st.warning("请输入文本")
    else:
        url_text = st.text_area("输入URL编码字符串", placeholder="https%3A%2F%2Fexample.com%3Fname%3D%E5%BC%A0%E4%B8%89%26age%3D30", height=120)
        if st.button("解码", key="url_decode"):
            if url_text.strip():
                try:
                    decoded = urllib.parse.unquote(url_text.strip())
                    st.success("解码结果")
                    st.code(decoded, language="text")
                except Exception:
                    st.error("无效的URL编码字符串")


def regex_tester():
    """正则表达式测试工具"""
    st.title("正则表达式测试工具")
    st.markdown("在线测试正则表达式。")

    pattern = st.text_input("正则表达式", placeholder=r"\d{3}-\d{4}-\d{4}")
    flags_list = st.multiselect(
        "标志",
        options=["IGNORECASE (忽略大小写)", "MULTILINE (多行模式)", "DOTALL (.匹配换行)"],
        default=[],
    )
    test_text = st.text_area("测试文本", placeholder="电话: 138-1234-5678", height=120)

    if st.button("测试匹配", type="primary", key="regex_test"):
        if not pattern.strip():
            st.warning("请输入正则表达式")
        elif not test_text.strip():
            st.warning("请输入测试文本")
        else:
            try:
                flag = 0
                if "IGNORECASE (忽略大小写)" in flags_list:
                    flag |= re.IGNORECASE
                if "MULTILINE (多行模式)" in flags_list:
                    flag |= re.MULTILINE
                if "DOTALL (.匹配换行)" in flags_list:
                    flag |= re.DOTALL

                compiled = re.compile(pattern, flag)
                matches = list(compiled.finditer(test_text))

                if matches:
                    st.success(f"找到 {len(matches)} 处匹配")

                    # 高亮显示匹配结果
                    highlighted = test_text
                    offset = 0
                    for m in matches:
                        start = m.start() + offset
                        end = m.end() + offset
                        tag = f"**:red[{m.group()}]**"
                        highlighted = highlighted[:start] + tag + highlighted[end:]
                        offset += len(tag) - len(m.group())

                    st.markdown(highlighted)

                    # 显示匹配详情
                    with st.expander("匹配详情"):
                        for i, m in enumerate(matches):
                            st.markdown(f"**匹配 {i+1}**: `{m.group()}` (位置: {m.start()}-{m.end()})")
                            if m.groups():
                                for j, g in enumerate(m.groups()):
                                    st.markdown(f"&nbsp;&nbsp;&nbsp;&nbsp;组{j+1}: `{g}`")
                else:
                    st.info("未找到匹配")
            except re.error as e:
                st.error(f"正则表达式错误: {e}")


# ==================== 工具注册表 ====================

TOOLS = {
    "JSON转换工具": json_formatter,
    "时间戳转换工具": timestamp_converter,
    "Base64编解码": base64_tool,
    "URL编解码": url_tool,
    "正则表达式测试": regex_tester,
}


# ==================== 主入口 ====================

def main():
    st.set_page_config(page_title="开发小工具集", page_icon="🛠️", layout="wide")

    # 左侧菜单
    with st.sidebar:
        st.title("🛠️ 工具菜单")
        st.markdown("---")
        selected_tool = st.radio(
            "选择工具",
            options=list(TOOLS.keys()),
            index=0,
        )

    # 右侧主区域渲染对应工具
    TOOLS[selected_tool]()


if __name__ == "__main__":
    main()
