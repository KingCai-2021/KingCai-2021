import streamlit as st
import pandas as pd
import json
import time
import io
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Any, Optional
import os
from address_parser import AddressParser, AddressParseResult

st.set_page_config(
    page_title="中国地址批量解析工具",
    page_icon="📍",
    layout="wide",
    initial_sidebar_state="expanded"
)

if 'parser' not in st.session_state:
    st.session_state.parser = AddressParser()
if 'results' not in st.session_state:
    st.session_state.results = None
if 'failed_addresses' not in st.session_state:
    st.session_state.failed_addresses = []
if 'processing' not in st.session_state:
    st.session_state.processing = False

def parse_addresses_batch(addresses: List[str], max_workers: int = 4) -> tuple:
    results = []
    failed = []
    total = len(addresses)
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_address = {
            executor.submit(st.session_state.parser.parse, addr, idx): (addr, idx) 
            for idx, addr in enumerate(addresses)
        }
        
        completed = 0
        for future in as_completed(future_to_address):
            addr, idx = future_to_address[future]
            completed += 1
            
            try:
                result = future.result()
                if result.success:
                    results.append({
                        '原始地址': addr,
                        '省': result.province,
                        '市': result.city,
                        '区/县': result.district,
                        '详细地址': result.detail,
                        '完整标准地址': result.full_address,
                        '解析状态': '成功'
                    })
                else:
                    failed.append({
                        '原始地址': addr,
                        '失败原因': result.error_message
                    })
                    results.append({
                        '原始地址': addr,
                        '省': '',
                        '市': '',
                        '区/县': '',
                        '详细地址': '',
                        '完整标准地址': '',
                        '解析状态': f'失败: {result.error_message}'
                    })
            except Exception as e:
                failed.append({
                    '原始地址': addr,
                    '失败原因': str(e)
                })
                results.append({
                    '原始地址': addr,
                    '省': '',
                    '市': '',
                    '区/县': '',
                    '详细地址': '',
                    '完整标准地址': '',
                    '解析状态': f'失败: {str(e)}'
                })
            
            progress = completed / total
            progress_bar.progress(progress)
            
            elapsed_time = time.time() - start_time
            speed = completed / elapsed_time if elapsed_time > 0 else 0
            remaining = (total - completed) / speed if speed > 0 else 0
            
            status_text.text(
                f"处理进度: {completed}/{total} | "
                f"速度: {speed:.1f} 条/秒 | "
                f"已用时间: {elapsed_time:.1f}秒 | "
                f"预计剩余: {remaining:.1f}秒"
            )
    
    total_time = time.time() - start_time
    progress_bar.empty()
    status_text.empty()
    
    return results, failed, total_time

def load_addresses_from_file(file) -> List[str]:
    file_extension = file.name.split('.')[-1].lower()
    
    if file_extension == 'csv':
        df = pd.read_csv(file)
    elif file_extension in ['xlsx', 'xls']:
        df = pd.read_excel(file)
    elif file_extension == 'txt':
        content = file.read().decode('utf-8')
        addresses = [line.strip() for line in content.split('\n') if line.strip()]
        return addresses
    else:
        raise ValueError("不支持的文件格式")
    
    if df.empty:
        raise ValueError("文件为空")
    
    first_column = df.iloc[:, 0]
    addresses = [str(addr).strip() for addr in first_column if pd.notna(addr) and str(addr).strip()]
    
    return addresses

def main():
    st.title("📍 中国地址批量解析工具")
    st.markdown("---")
    
    with st.sidebar:
        st.header("⚙️ 配置选项")
        
        max_workers = st.slider(
            "并发线程数",
            min_value=1,
            max_value=16,
            value=4,
            help="增加线程数可以提高处理速度，但会消耗更多资源"
        )
        
        st.markdown("---")
        st.header("📊 统计信息")
        
        if st.session_state.results is not None:
            df = pd.DataFrame(st.session_state.results)
            success_count = len([r for r in st.session_state.results if r['解析状态'] == '成功'])
            total_count = len(st.session_state.results)
            
            st.metric("总计处理", f"{total_count} 条")
            st.metric("成功解析", f"{success_count} 条")
            st.metric("失败解析", f"{total_count - success_count} 条")
            st.metric("成功率", f"{success_count/total_count*100:.1f}%")
        
        st.markdown("---")
        st.header("ℹ️ 使用说明")
        st.markdown("""
        1. 上传文件或直接粘贴地址
        2. 点击"开始解析"按钮
        3. 等待处理完成
        4. 下载解析结果
        
        **支持的文件格式:**
        - CSV (.csv)
        - Excel (.xlsx, .xls)
        - 文本文件 (.txt)
        
        **地址格式示例:**
        - 北京市朝阳区建国路88号
        - 上海市浦东新区世纪大道1号
        - 广东省深圳市南山区科技园
        """)
    
    tab1, tab2 = st.tabs(["📤 上传文件", "📝 直接输入"])
    
    with tab1:
        st.subheader("上传地址文件")
        uploaded_file = st.file_uploader(
            "选择文件",
            type=['csv', 'xlsx', 'xls', 'txt'],
            help="文件第一列应为地址数据"
        )
        
        if uploaded_file:
            try:
                addresses = load_addresses_from_file(uploaded_file)
                st.success(f"✅ 成功加载 {len(addresses)} 条地址")
                
                with st.expander("查看前10条地址"):
                    for i, addr in enumerate(addresses[:10], 1):
                        st.text(f"{i}. {addr}")
                
                if st.button("🚀 开始解析", key="parse_file", disabled=st.session_state.processing):
                    st.session_state.processing = True
                    with st.spinner("正在解析地址..."):
                        results, failed, total_time = parse_addresses_batch(addresses, max_workers)
                        st.session_state.results = results
                        st.session_state.failed_addresses = failed
                    
                    st.session_state.processing = False
                    st.success(f"✅ 解析完成！总用时: {total_time:.2f}秒")
                    st.balloons()
                    
            except Exception as e:
                st.error(f"❌ 加载文件失败: {str(e)}")
    
    with tab2:
        st.subheader("直接输入地址")
        address_text = st.text_area(
            "输入地址（每行一个）",
            height=300,
            placeholder="北京市朝阳区建国路88号\n上海市浦东新区世纪大道1号\n广东省深圳市南山区科技园"
        )
        
        if address_text.strip():
            addresses = [line.strip() for line in address_text.split('\n') if line.strip()]
            st.info(f"📝 共输入 {len(addresses)} 条地址")
            
            if st.button("🚀 开始解析", key="parse_text", disabled=st.session_state.processing):
                st.session_state.processing = True
                with st.spinner("正在解析地址..."):
                    results, failed, total_time = parse_addresses_batch(addresses, max_workers)
                    st.session_state.results = results
                    st.session_state.failed_addresses = failed
                
                st.session_state.processing = False
                st.success(f"✅ 解析完成！总用时: {total_time:.2f}秒")
                st.balloons()
    
    if st.session_state.results:
        st.markdown("---")
        st.header("📋 解析结果")
        
        df = pd.DataFrame(st.session_state.results)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            csv_data = df.to_csv(index=False, encoding='utf-8-sig')
            st.download_button(
                label="📥 下载 CSV",
                data=csv_data,
                file_name=f"address_parsed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv"
            )
        
        with col2:
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='解析结果')
            excel_data = output.getvalue()
            
            st.download_button(
                label="📥 下载 Excel",
                data=excel_data,
                file_name=f"address_parsed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
        
        with col3:
            json_data = df.to_json(orient='records', force_ascii=False, indent=2)
            st.download_button(
                label="📥 下载 JSON",
                data=json_data,
                file_name=f"address_parsed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json"
            )
        
        st.dataframe(df, use_container_width=True, height=400)
        
        if st.session_state.failed_addresses:
            st.markdown("---")
            st.header("⚠️ 解析失败的地址")
            failed_df = pd.DataFrame(st.session_state.failed_addresses)
            st.dataframe(failed_df, use_container_width=True)
            
            if st.button("🔄 重新解析失败的地址"):
                failed_addrs = [item['原始地址'] for item in st.session_state.failed_addresses]
                st.session_state.processing = True
                with st.spinner("正在重新解析..."):
                    retry_results, retry_failed, retry_time = parse_addresses_batch(failed_addrs, max_workers)
                    
                    for result in retry_results:
                        for i, original_result in enumerate(st.session_state.results):
                            if original_result['原始地址'] == result['原始地址']:
                                st.session_state.results[i] = result
                                break
                    
                    st.session_state.failed_addresses = retry_failed
                
                st.session_state.processing = False
                st.success(f"✅ 重新解析完成！用时: {retry_time:.2f}秒")
                st.rerun()
        
        if st.button("🗑️ 清除结果"):
            st.session_state.results = None
            st.session_state.failed_addresses = []
            st.rerun()

if __name__ == "__main__":
    main()
