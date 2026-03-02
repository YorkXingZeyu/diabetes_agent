"""
map_service.py — 百度地图 API 封装
提供地理编码和周边医院搜索功能。
需要在「设置」中配置百度地图 AK（应用密钥）。
申请地址：https://lbsyun.baidu.com/
"""

import requests

GEOCODE_URL = "https://api.map.baidu.com/geocoding/v3/"
PLACE_URL   = "https://api.map.baidu.com/place/v2/search"


def geocode_address(address: str, ak: str) -> tuple[float | None, float | None, str]:
    """
    将文字地址转换为经纬度。
    返回 (lat, lng, error_message)，成功时 error_message 为空字符串。
    """
    try:
        resp = requests.get(
            GEOCODE_URL,
            params={"address": address, "output": "json", "ak": ak},
            timeout=8,
        )
        data = resp.json()
        if data.get("status") != 0:
            return None, None, f"地理编码失败（{data.get('message', data.get('status'))}）"
        loc = data["result"]["location"]
        return float(loc["lat"]), float(loc["lng"]), ""
    except requests.exceptions.Timeout:
        return None, None, "百度地图请求超时，请检查网络"
    except Exception as e:
        return None, None, f"请求失败：{e}"


def search_nearby_hospitals(lat: float, lng: float, dept: str,
                            ak: str, radius: int = 5000) -> tuple[list[dict], str]:
    """
    在 (lat, lng) 附近 radius 米内搜索医院。
    返回 (results, error_message)，results 为医院信息列表。
    每条记录包含：name, address, telephone, distance（米），detail_url。
    """
    keyword = f"医院 {dept}" if dept else "医院"
    try:
        resp = requests.get(
            PLACE_URL,
            params={
                "query":    keyword,
                "location": f"{lat},{lng}",
                "radius":   radius,
                "output":   "json",
                "scope":    2,          # scope=2 返回详情（含电话）
                "page_size": 10,
                "page_num":  0,
                "ak":       ak,
            },
            timeout=10,
        )
        data = resp.json()
        if data.get("status") != 0:
            return [], f"医院搜索失败（{data.get('message', data.get('status'))}）"

        results = []
        for item in data.get("results", []):
            detail = item.get("detail_info", {})
            results.append({
                "name":      item.get("name", ""),
                "address":   item.get("address", ""),
                "telephone": detail.get("phone", item.get("telephone", "暂无电话")),
                "distance":  item.get("distance", None),  # 单位：米
                "tag":       item.get("detail_info", {}).get("tag", ""),
                "detail_url": item.get("detail_info", {}).get("detail_url", ""),
            })
        return results, ""
    except requests.exceptions.Timeout:
        return [], "百度地图搜索超时，请检查网络"
    except Exception as e:
        return [], f"搜索失败：{e}"
