from typing import Dict, Any, List
import re

class TrainingDataExtractor:
    @staticmethod
    def extract_user_info(user_input: str) -> Dict[str, Any]:
        result = {
            "weight": None,
            "squat": None,
            "bench": None,
            "deadlift": None,
            "training_level": None,
            "goal": None,
            "timeframe": None
        }
        
        weight_match = re.search(r'体重\s*(\d+\.?\d*)\s*kg', user_input)
        if weight_match:
            result["weight"] = float(weight_match.group(1))
        
        squat_match = re.search(r'深蹲\s*(\d+\.?\d*)\s*kg', user_input)
        if squat_match:
            result["squat"] = float(squat_match.group(1))
        
        bench_match = re.search(r'卧推\s*(\d+\.?\d*)\s*kg', user_input)
        if bench_match:
            result["bench"] = float(bench_match.group(1))
        
        deadlift_match = re.search(r'硬拉\s*(\d+\.?\d*)\s*kg', user_input)
        if deadlift_match:
            result["deadlift"] = float(deadlift_match.group(1))
        
        timeframe_match = re.search(r'(\d+)\s*(?:周|月)', user_input)
        if timeframe_match:
            result["timeframe"] = timeframe_match.group(0)
        
        if "突破" in user_input or "提高" in user_input:
            result["goal"] = "力量提升"
        elif "增肌" in user_input or "肌肉" in user_input:
            result["goal"] = "增肌"
        
        return result
    
    @staticmethod
    def extract_feedback(feedback_text: str) -> Dict[str, Any]:
        result = {
            "rpe": None,
            "rir": None,
            "completion_rate": None,
            "issues": [],
            "positive_points": []
        }
        
        rpe_match = re.search(r'RPE\s*:?\s*(\d+\.?\d*)', feedback_text, re.IGNORECASE)
        if rpe_match:
            result["rpe"] = float(rpe_match.group(1))
        
        rir_match = re.search(r'RIR\s*:?\s*(\d+\.?\d*)', feedback_text, re.IGNORECASE)
        if rir_match:
            result["rir"] = float(rir_match.group(1))
        
        if "完成" in feedback_text or "成功" in feedback_text:
            result["completion_rate"] = 1.0
        elif "部分完成" in feedback_text:
            result["completion_rate"] = 0.7
        elif "未完成" in feedback_text or "失败" in feedback_text:
            result["completion_rate"] = 0.3
        
        if "疲劳" in feedback_text or "累" in feedback_text:
            result["issues"].append("疲劳度较高")
        
        if "轻松" in feedback_text or "有余力" in feedback_text:
            result["positive_points"].append("强度适中")
        
        return result
    
    @staticmethod
    def calculate_training_level(squat: float, bench: float, deadlift: float, weight: float) -> str:
        total = squat + bench + deadlift
        wilks = total / (weight ** 0.6667)
        
        if wilks < 200:
            return "新手"
        elif wilks < 300:
            return "中级"
        else:
            return "高级"
    
    @staticmethod
    def estimate_1rm(weight: float, reps: int) -> float:
        if reps == 1:
            return weight
        
        formulas = {
            "epley": weight * (1 + reps / 30),
            "brzycki": weight * 36 / (37 - reps),
            "lander": weight * 100 / (101.3 - 2.67 * reps),
            "lombardi": weight * reps ** 0.10
        }
        
        estimates = [formula(weight, reps) for formula in formulas.values()]
        return sum(estimates) / len(estimates)
