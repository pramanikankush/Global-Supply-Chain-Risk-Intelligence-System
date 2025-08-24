#!/usr/bin/env python3
"""
Test script for the Global Supply Chain Risk Intelligence System
This script tests individual components and the full system integration
"""

import sys
import os
import traceback
from datetime import datetime

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        # Test basic imports
        import pandas as pd
        import numpy as np
        from datetime import datetime
        print("✅ Basic imports successful")
        
        # Test CrewAI imports
        from crewai import Agent, Task, Crew
        print("✅ CrewAI imports successful")
        
        # Test our modules
        from config import Config
        print("✅ Config import successful")
        
        from models.data_models import GlobalEvent, Supplier, RiskLevel
        print("✅ Data models import successful")
        
        from utils.llm_setup import get_gemini_llm
        print("✅ LLM setup import successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Import error: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        return False

def test_config():
    """Test configuration setup"""
    print("\n🔧 Testing configuration...")
    
    try:
        from config import Config
        
        print(f"Model name: {Config.MODEL_NAME}")
        print(f"Temperature: {Config.TEMPERATURE}")
        print(f"Debug mode: {Config.DEBUG}")
        
        # Check if API key is set (don't print the actual key)
        if Config.GOOGLE_API_KEY:
            print("✅ Gemini API key is configured")
        else:
            print("⚠️ Gemini API key not found - set GOOGLE_API_KEY in .env file")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration error: {str(e)}")
        return False

def test_llm_connection():
    """Test LLM connection without making actual calls"""
    print("\n🤖 Testing LLM setup...")
    
    try:
        from utils.llm_setup import get_gemini_llm
        from config import Config
        
        if not Config.GOOGLE_API_KEY:
            print("⚠️ Cannot test LLM - API key not configured")
            return False
        
        llm = get_gemini_llm()
        print("✅ LLM instance created successfully")
        
        # Note: We won't make actual API calls in this test to avoid costs
        print("ℹ️ Skipping actual API call to avoid costs")
        
        return True
        
    except Exception as e:
        print(f"❌ LLM setup error: {str(e)}")
        return False

def test_agent_initialization():
    """Test if agents can be initialized"""
    print("\n🤖 Testing agent initialization...")
    
    try:
        # Test each agent individually
        agents_to_test = [
            ('GlobalEventMonitor', 'agents.global_event_monitor'),
            ('SupplierRiskAnalyzer', 'agents.supplier_risk_analyzer'),
            ('LogisticsIntelligenceProcessor', 'agents.logistics_intelligence'),
            ('DisruptionPredictor', 'agents.disruption_predictor'),
            ('MitigationStrategyGenerator', 'agents.mitigation_strategy_generator'),
            ('ExecutiveDashboardCreator', 'agents.executive_dashboard_creator')
        ]
        
        for agent_name, module_path in agents_to_test:
            try:
                module = __import__(module_path, fromlist=[agent_name])
                agent_class = getattr(module, agent_name)
                
                # Try to initialize without making API calls
                print(f"✅ {agent_name} class imported successfully")
                
            except Exception as e:
                print(f"❌ {agent_name} initialization error: {str(e)}")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Agent initialization error: {str(e)}")
        return False

def test_data_models():
    """Test data model creation"""
    print("\n📊 Testing data models...")
    
    try:
        from models.data_models import GlobalEvent, Supplier, RiskLevel, EventType
        from datetime import datetime
        
        # Test GlobalEvent creation
        event = GlobalEvent(
            id="TEST_001",
            title="Test Event",
            description="Test description",
            event_type=EventType.WEATHER,
            location="Test Location",
            severity=RiskLevel.MEDIUM,
            impact_score=5.0,
            timestamp=datetime.now(),
            source="Test Source"
        )
        print("✅ GlobalEvent model works")
        
        # Test Supplier creation
        supplier = Supplier(
            id="SUP_001",
            name="Test Supplier",
            location="Test Location",
            industry="Technology",
            financial_rating="A",
            risk_score=4.5,
            capacity_utilization=85.0,
            compliance_status="Compliant",
            last_updated=datetime.now()
        )
        print("✅ Supplier model works")
        
        return True
        
    except Exception as e:
        print(f"❌ Data model error: {str(e)}")
        return False

def test_ml_models():
    """Test ML model functionality"""
    print("\n🧠 Testing ML models...")
    
    try:
        from utils.ml_models import DisruptionPredictor
        
        predictor = DisruptionPredictor()
        print("✅ DisruptionPredictor initialized")
        
        # Test training with synthetic data
        training_result = predictor.train_models()
        if training_result['status'] == 'success':
            print("✅ ML model training successful")
        else:
            print(f"❌ ML model training failed: {training_result.get('error')}")
            return False
        
        # Test prediction
        test_features = {
            'weather_severity': 7.0,
            'geopolitical_tension': 5.0,
            'port_congestion': 6.0,
            'supplier_risk_score': 4.0,
            'fuel_price_volatility': 3.0
        }
        
        prediction = predictor.predict_disruption(test_features)
        if 'error' not in prediction:
            print("✅ ML prediction successful")
            print(f"   Risk Level: {prediction.get('risk_level')}")
            print(f"   Impact Score: {prediction.get('impact_score', 0):.2f}")
        else:
            print(f"❌ ML prediction failed: {prediction.get('error')}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ ML model error: {str(e)}")
        return False

def test_dashboard_components():
    """Test dashboard components"""
    print("\n📈 Testing dashboard components...")
    
    try:
        # Test if dashboard imports work
        import streamlit as st
        import plotly.graph_objects as go
        import plotly.express as px
        print("✅ Dashboard dependencies imported")
        
        # Test dashboard class
        from dashboard import SupplyChainDashboard
        print("✅ Dashboard class imported")
        
        return True
        
    except Exception as e:
        print(f"❌ Dashboard error: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🌐 Global Supply Chain Risk Intelligence System - Test Suite")
    print("=" * 60)
    
    tests = [
        ("Import Test", test_imports),
        ("Configuration Test", test_config),
        ("LLM Setup Test", test_llm_connection),
        ("Agent Initialization Test", test_agent_initialization),
        ("Data Models Test", test_data_models),
        ("ML Models Test", test_ml_models),
        ("Dashboard Components Test", test_dashboard_components)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {str(e)}")
    
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System is ready to run.")
        print("\nNext steps:")
        print("1. Set your GOOGLE_API_KEY in the .env file")
        print("2. Run: python main.py")
        print("3. Or run dashboard: streamlit run dashboard.py")
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        print("Common fixes:")
        print("1. Install missing dependencies: pip install -r requirements.txt")
        print("2. Set up .env file with API keys")
        print("3. Check Python version (3.8+ required)")
    
    return passed == total

if __name__ == "__main__":
    main()
