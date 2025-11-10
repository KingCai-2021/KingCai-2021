#!/usr/bin/env python
# -*- coding: utf-8 -*-

import sys
import time
from address_parser import AddressParser

def test_address_parser():
    print("=" * 60)
    print("地址解析器测试")
    print("=" * 60)
    print()
    
    parser = AddressParser()
    
    test_addresses = [
        "北京市朝阳区建国路88号SOHO现代城",
        "上海市浦东新区世纪大道1号东方明珠",
        "广东省深圳市南山区科技园中区科苑路15号",
        "浙江省杭州市西湖区文一西路969号",
        "天津市和平区南京路219号",
        "重庆市渝中区解放碑邹容路68号",
        "朝阳区北京市建国路99号",  # 乱序
        "深圳南山区科技园",  # 简略
        "内蒙古呼和浩特市新城区成吉思汗大街1号",  # 自治区
        "新疆乌鲁木齐市天山区解放北路1号",
        "",  # 空地址
        "这是一个无效地址123456",  # 无效地址
    ]
    
    print(f"测试地址数量: {len(test_addresses)}")
    print("-" * 60)
    print()
    
    success_count = 0
    failed_count = 0
    total_time = 0
    
    for i, address in enumerate(test_addresses, 1):
        print(f"[{i}/{len(test_addresses)}] 测试地址: {address if address else '(空)'}")
        
        start_time = time.time()
        result = parser.parse(address)
        elapsed_time = time.time() - start_time
        total_time += elapsed_time
        
        if result.success:
            success_count += 1
            print(f"  ✓ 解析成功 ({elapsed_time:.3f}秒)")
            print(f"    省: {result.province}")
            print(f"    市: {result.city}")
            print(f"    区/县: {result.district}")
            print(f"    详细地址: {result.detail}")
            print(f"    完整地址: {result.full_address}")
        else:
            failed_count += 1
            print(f"  ✗ 解析失败 ({elapsed_time:.3f}秒)")
            print(f"    原因: {result.error_message}")
        
        print()
    
    print("=" * 60)
    print("测试结果统计")
    print("=" * 60)
    print(f"总计: {len(test_addresses)} 条")
    print(f"成功: {success_count} 条")
    print(f"失败: {failed_count} 条")
    print(f"成功率: {success_count/len(test_addresses)*100:.1f}%")
    print(f"总用时: {total_time:.3f}秒")
    print(f"平均速度: {len(test_addresses)/total_time:.1f} 条/秒")
    print()
    
    cache_info = parser.get_cache_info()
    print("缓存信息:")
    print(f"  缓存大小: {cache_info['cache_size']}")
    print(f"  LRU缓存: {cache_info['cpca_cache_info']}")
    print()
    
    print("=" * 60)
    print("测试完成！")
    print("=" * 60)
    
    return success_count, failed_count

if __name__ == "__main__":
    try:
        success, failed = test_address_parser()
        
        if failed > 0:
            print("\n注意: 部分地址解析失败是正常的（如空地址、无效地址）")
        
        sys.exit(0)
    except Exception as e:
        print(f"\n错误: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
