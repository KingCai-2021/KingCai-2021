import re
from typing import Optional, Dict, Any
from dataclasses import dataclass
from functools import lru_cache
import cpca

@dataclass
class AddressParseResult:
    success: bool
    province: str = ""
    city: str = ""
    district: str = ""
    detail: str = ""
    full_address: str = ""
    error_message: str = ""
    original_address: str = ""

class AddressParser:
    def __init__(self):
        self.cache = {}
        self._init_patterns()
    
    def _init_patterns(self):
        self.cleanup_patterns = [
            (r'\s+', ''),
            (r'[，。；！？]', ','),
        ]
        
        self.province_suffix = ['省', '市', '自治区', '特别行政区']
        self.city_suffix = ['市', '地区', '自治州', '盟']
        self.district_suffix = ['区', '县', '市', '旗', '自治县', '自治旗']
    
    def _clean_address(self, address: str) -> str:
        cleaned = address.strip()
        
        for pattern, replacement in self.cleanup_patterns:
            cleaned = re.sub(pattern, replacement, cleaned)
        
        return cleaned
    
    def _normalize_components(self, province: str, city: str, district: str) -> tuple:
        if province and not any(province.endswith(suffix) for suffix in self.province_suffix):
            if province in ['北京', '天津', '上海', '重庆']:
                province += '市'
            elif province in ['内蒙古', '广西', '西藏', '宁夏', '新疆']:
                province += '自治区'
            elif province in ['香港', '澳门']:
                province += '特别行政区'
            else:
                province += '省'
        
        if city and not any(city.endswith(suffix) for suffix in self.city_suffix):
            if city not in ['北京', '天津', '上海', '重庆']:
                city += '市'
        
        if district and not any(district.endswith(suffix) for suffix in self.district_suffix):
            district += '区'
        
        return province, city, district
    
    def _handle_special_cases(self, address: str, result: Dict[str, Any]) -> Dict[str, Any]:
        municipalities = ['北京市', '天津市', '上海市', '重庆市']
        
        if result.get('省') in municipalities:
            if not result.get('市') or result['市'] == result['省']:
                result['市'] = result['省']
        
        if result.get('省') == result.get('市'):
            if result['省'] in municipalities:
                pass
            else:
                result['市'] = ''
        
        return result
    
    @lru_cache(maxsize=10000)
    def _parse_with_cpca(self, address: str) -> Optional[Dict[str, Any]]:
        try:
            df = cpca.transform([address])
            if df is not None and not df.empty:
                row = df.iloc[0]
                
                result = {
                    '省': str(row['省']) if pd.notna(row['省']) else '',
                    '市': str(row['市']) if pd.notna(row['市']) else '',
                    '区': str(row['区']) if pd.notna(row['区']) else '',
                    '地址': str(row['地址']) if '地址' in row and pd.notna(row['地址']) else ''
                }
                
                result = self._handle_special_cases(address, result)
                
                province, city, district = self._normalize_components(
                    result['省'], result['市'], result['区']
                )
                result['省'] = province
                result['市'] = city
                result['区'] = district
                
                return result
            return None
        except Exception as e:
            return None
    
    def parse(self, address: str, index: Optional[int] = None) -> AddressParseResult:
        if not address or not address.strip():
            return AddressParseResult(
                success=False,
                error_message="地址为空",
                original_address=address
            )
        
        if address in self.cache:
            cached = self.cache[address]
            return AddressParseResult(**cached)
        
        cleaned_address = self._clean_address(address)
        
        try:
            parsed = self._parse_with_cpca(cleaned_address)
            
            if parsed:
                province = parsed.get('省', '')
                city = parsed.get('市', '')
                district = parsed.get('区', '')
                detail = parsed.get('地址', '')
                
                full_address_parts = [
                    p for p in [province, city, district, detail] if p
                ]
                full_address = ''.join(full_address_parts)
                
                if not province and not city and not district:
                    result = AddressParseResult(
                        success=False,
                        error_message="无法识别地址信息",
                        original_address=address
                    )
                else:
                    result = AddressParseResult(
                        success=True,
                        province=province,
                        city=city,
                        district=district,
                        detail=detail,
                        full_address=full_address,
                        original_address=address
                    )
                
                self.cache[address] = {
                    'success': result.success,
                    'province': result.province,
                    'city': result.city,
                    'district': result.district,
                    'detail': result.detail,
                    'full_address': result.full_address,
                    'error_message': result.error_message,
                    'original_address': result.original_address
                }
                
                return result
            else:
                return AddressParseResult(
                    success=False,
                    error_message="解析引擎返回空结果",
                    original_address=address
                )
                
        except Exception as e:
            return AddressParseResult(
                success=False,
                error_message=f"解析异常: {str(e)}",
                original_address=address
            )
    
    def parse_batch(self, addresses: list) -> list:
        results = []
        for idx, address in enumerate(addresses):
            result = self.parse(address, idx)
            results.append(result)
        return results
    
    def clear_cache(self):
        self.cache.clear()
        self._parse_with_cpca.cache_clear()
    
    def get_cache_info(self) -> Dict[str, Any]:
        return {
            'cache_size': len(self.cache),
            'cpca_cache_info': self._parse_with_cpca.cache_info()._asdict()
        }

import pandas as pd
