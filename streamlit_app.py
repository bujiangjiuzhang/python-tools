import streamlit as st
import json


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
    """时间戳转换工具（示例）"""
    st.title("时间戳转换工具")
    st.markdown("Unix时间戳与日期时间互转。")
    st.info("功能开发中，敬请期待...")


def base64_tool():
    """Base64编解码工具（示例）"""
    st.title("Base64 编解码工具")
    st.markdown("Base64编码与解码。")
    st.info("功能开发中，敬请期待...")


def url_tool():
    """URL编解码工具（示例）"""
    st.title("URL 编解码工具")
    st.markdown("URL编码与解码。")
    st.info("功能开发中，敬请期待...")


def regex_tester():
    """正则表达式测试工具（示例）"""
    st.title("正则表达式测试工具")
    st.markdown("在线测试正则表达式。")
    st.info("功能开发中，敬请期待...")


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
