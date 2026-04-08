import json
from typing import Dict, Any, List
from datetime import datetime

class TrainingPlanFormatter:
    @staticmethod
    def format_plan_for_display(plan_data: Dict[str, Any]) -> str:
        formatted = []
        
        formatted.append("=" * 60)
        formatted.append("力量举训练计划")
        formatted.append("=" * 60)
        
        if "user_assessment" in plan_data:
            formatted.append("\n【用户评估】")
            formatted.append("-" * 40)
            formatted.append(plan_data["user_assessment"]["assessment"])
        
        if "periodization" in plan_data:
            formatted.append("\n【周期规划】")
            formatted.append("-" * 40)
            formatted.append(plan_data["periodization"]["periodization_plan"])
        
        if "specialist_plans" in plan_data:
            formatted.append("\n【专项训练计划】")
            formatted.append("-" * 40)
            for exercise, plan in plan_data["specialist_plans"].items():
                formatted.append(f"\n{exercise}专项：")
                formatted.append(plan["specialist_plan"])
        
        if "recovery_plan" in plan_data:
            formatted.append("\n【恢复建议】")
            formatted.append("-" * 40)
            formatted.append(plan_data["recovery_plan"]["recovery_plan"])
        
        formatted.append("\n" + "=" * 60)
        formatted.append(f"计划生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        formatted.append("=" * 60)
        
        return "\n".join(formatted)
    
    @staticmethod
    def format_weekly_plan(weekly_data: Dict[str, Any], week_number: int) -> str:
        formatted = []
        
        formatted.append(f"\n{'=' * 50}")
        formatted.append(f"第 {week_number} 周训练计划")
        formatted.append(f"{'=' * 50}")
        
        for day, exercises in weekly_data.items():
            formatted.append(f"\n【{day}】")
            for exercise in exercises:
                formatted.append(f"  - {exercise['name']}: {exercise['sets']}x{exercise['reps']} @ {exercise['weight']}kg (RPE {exercise.get('rpe', 'N/A')})")
        
        return "\n".join(formatted)
    
    @staticmethod
    def format_adjustment(adjustment_data: Dict[str, Any]) -> str:
        formatted = []
        
        formatted.append("=" * 50)
        formatted.append("训练计划调整")
        formatted.append("=" * 50)
        
        if "adjustment_plan" in adjustment_data:
            formatted.append("\n调整内容：")
            formatted.append(adjustment_data["adjustment_plan"])
        
        if "next_week_adjustments" in adjustment_data:
            formatted.append("\n下周调整：")
            adjustments = adjustment_data["next_week_adjustments"]
            
            if "squat_adjustment" in adjustments:
                formatted.append(f"\n深蹲：{adjustments['squat_adjustment']}")
            if "bench_adjustment" in adjustments:
                formatted.append(f"\n卧推：{adjustments['bench_adjustment']}")
            if "deadlift_adjustment" in adjustments:
                formatted.append(f"\n硬拉：{adjustments['deadlift_adjustment']}")
        
        return "\n".join(formatted)
    
    @staticmethod
    def export_to_json(plan_data: Dict[str, Any], filename: str):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(plan_data, f, ensure_ascii=False, indent=2)
    
    @staticmethod
    def export_to_markdown(plan_data: Dict[str, Any], filename: str):
        markdown_content = TrainingPlanFormatter.format_plan_for_display(plan_data)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
