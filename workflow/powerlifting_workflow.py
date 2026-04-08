from typing import Dict, Any, List, TypedDict, Annotated
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
import operator

class TrainingPlanState(TypedDict):
    messages: Annotated[List[str], operator.add]
    user_input: str
    user_goal: str
    assessment_result: Dict[str, Any]
    periodization_plan: Dict[str, Any]
    specialist_plans: Dict[str, Any]
    recovery_plan: Dict[str, Any]
    final_plan: Dict[str, Any]
    feedback: str
    adjustment_result: Dict[str, Any]

class PowerliftingWorkflow:
    def __init__(self, agents: Dict[str, Any]):
        self.agents = agents
        self.workflow = StateGraph(TrainingPlanState)
        self._build_graph()
    
    def _build_graph(self):
        self.workflow.set_entry_point("assessment")
        
        self.workflow.add_node("assessment", self._assessment_node)
        self.workflow.add_node("periodization", self._periodization_node)
        self.workflow.add_node("specialist_coaches", self._specialist_coaches_node)
        self.workflow.add_node("recovery", self._recovery_node)
        self.workflow.add_node("integration", self._integration_node)
        self.workflow.add_node("dynamic_adjustment", self._dynamic_adjustment_node)
        
        self.workflow.add_edge("assessment", "periodization")
        self.workflow.add_edge("periodization", "specialist_coaches")
        self.workflow.add_edge("specialist_coaches", "recovery")
        self.workflow.add_edge("recovery", "integration")
        self.workflow.add_edge("integration", END)
        
        self.workflow.add_conditional_edges(
            "integration",
            self._should_adjust,
            {
                "adjust": "dynamic_adjustment",
                "end": END
            }
        )
        
        self.workflow.add_edge("dynamic_adjustment", "periodization")
        
        self.app = self.workflow.compile()
    
    def _assessment_node(self, state: TrainingPlanState) -> TrainingPlanState:
        assessment_agent = self.agents.get("assessment")
        if not assessment_agent:
            raise ValueError("Assessment agent not found")
        
        result = assessment_agent.invoke({
            "user_input": state["user_input"]
        })
        
        state["assessment_result"] = result
        state["messages"].append(f"评估师完成分析：{result['assessment'][:200]}...")
        
        return state
    
    def _periodization_node(self, state: TrainingPlanState) -> TrainingPlanState:
        periodization_agent = self.agents.get("periodization")
        if not periodization_agent:
            raise ValueError("Periodization agent not found")
        
        result = periodization_agent.invoke({
            "assessment": state["assessment_result"]["assessment"],
            "goal": state["user_goal"]
        })
        
        state["periodization_plan"] = result
        state["messages"].append(f"周期规划师完成：{result['periodization_plan'][:200]}...")
        
        return state
    
    def _specialist_coaches_node(self, state: TrainingPlanState) -> TrainingPlanState:
        specialist_plans = {}
        
        exercises = ["深蹲", "卧推", "硬拉"]
        for exercise in exercises:
            coach_key = f"{exercise}_coach"
            coach = self.agents.get(coach_key)
            
            if coach:
                result = coach.invoke({
                    "periodization": state["periodization_plan"]["periodization_plan"],
                    "assessment": state["assessment_result"]["assessment"]
                })
                specialist_plans[exercise] = result
                state["messages"].append(f"{exercise}教练完成：{result['specialist_plan'][:200]}...")
        
        state["specialist_plans"] = specialist_plans
        
        return state
    
    def _recovery_node(self, state: TrainingPlanState) -> TrainingPlanState:
        recovery_agent = self.agents.get("recovery")
        if not recovery_agent:
            raise ValueError("Recovery agent not found")
        
        training_plan_summary = self._create_training_plan_summary(state)
        
        result = recovery_agent.invoke({
            "assessment": state["assessment_result"]["assessment"],
            "training_plan": training_plan_summary,
            "history_data": ""
        })
        
        state["recovery_plan"] = result
        state["messages"].append(f"康复专家完成：{result['recovery_plan'][:200]}...")
        
        return state
    
    def _integration_node(self, state: TrainingPlanState) -> TrainingPlanState:
        final_plan = {
            "user_assessment": state["assessment_result"],
            "periodization": state["periodization_plan"],
            "specialist_plans": state["specialist_plans"],
            "recovery_plan": state["recovery_plan"],
            "complete_plan": self._create_complete_plan(state)
        }
        
        state["final_plan"] = final_plan
        state["messages"].append("训练计划整合完成")
        
        return state
    
    def _dynamic_adjustment_node(self, state: TrainingPlanState) -> TrainingPlanState:
        adjustment_agent = self.agents.get("dynamic_adjustment")
        if not adjustment_agent:
            raise ValueError("Dynamic adjustment agent not found")
        
        current_plan_summary = self._create_training_plan_summary(state)
        
        result = adjustment_agent.invoke({
            "current_plan": current_plan_summary,
            "feedback": state["feedback"],
            "history_data": ""
        })
        
        state["adjustment_result"] = result
        state["messages"].append(f"动态调整完成：{result['adjustment_plan'][:200]}...")
        
        return state
    
    def _should_adjust(self, state: TrainingPlanState) -> str:
        if state.get("feedback") and len(state["feedback"]) > 10:
            return "adjust"
        return "end"
    
    def _create_training_plan_summary(self, state: TrainingPlanState) -> str:
        summary_parts = []
        
        if "assessment_result" in state:
            summary_parts.append(f"评估结果：{state['assessment_result']['assessment'][:300]}")
        
        if "periodization_plan" in state:
            summary_parts.append(f"周期规划：{state['periodization_plan']['periodization_plan'][:300]}")
        
        if "specialist_plans" in state:
            for exercise, plan in state["specialist_plans"].items():
                summary_parts.append(f"{exercise}计划：{plan['specialist_plan'][:200]}")
        
        return "\n\n".join(summary_parts)
    
    def _create_complete_plan(self, state: TrainingPlanState) -> str:
        plan_parts = []
        
        plan_parts.append("=" * 50)
        plan_parts.append("力量举训练计划")
        plan_parts.append("=" * 50)
        
        if "assessment_result" in state:
            plan_parts.append("\n【用户评估】")
            plan_parts.append(state["assessment_result"]["assessment"])
        
        if "periodization_plan" in state:
            plan_parts.append("\n【周期规划】")
            plan_parts.append(state["periodization_plan"]["periodization_plan"])
        
        if "specialist_plans" in state:
            plan_parts.append("\n【专项训练计划】")
            for exercise, plan in state["specialist_plans"].items():
                plan_parts.append(f"\n--- {exercise} ---")
                plan_parts.append(plan["specialist_plan"])
        
        if "recovery_plan" in state:
            plan_parts.append("\n【恢复建议】")
            plan_parts.append(state["recovery_plan"]["recovery_plan"])
        
        return "\n".join(plan_parts)
    
    def run(self, user_input: str, user_goal: str, feedback: str = "") -> Dict[str, Any]:
        initial_state = {
            "messages": [],
            "user_input": user_input,
            "user_goal": user_goal,
            "assessment_result": {},
            "periodization_plan": {},
            "specialist_plans": {},
            "recovery_plan": {},
            "final_plan": {},
            "feedback": feedback,
            "adjustment_result": {}
        }
        
        final_state = self.app.invoke(initial_state)
        
        return {
            "final_plan": final_state["final_plan"],
            "messages": final_state["messages"],
            "adjustment_result": final_state.get("adjustment_result", {})
        }
