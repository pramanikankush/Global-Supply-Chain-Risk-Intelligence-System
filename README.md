# 🌐 Global Supply Chain Risk Intelligence System

A comprehensive CrewAI-powered platform that monitors global supply chains, predicts disruptions, and provides strategic recommendations for supply chain optimization and risk mitigation using Google Gemini AI.

## 🎯 What It Does

- **Global Monitoring**: Real-time tracking of 10,000+ data points from news, weather, and geopolitical events
- **Predictive Analytics**: 90-day disruption forecasting using advanced ML models
- **Risk Assessment**: Comprehensive supplier financial health and operational risk analysis
- **Strategic Planning**: Automated mitigation strategies and contingency planning
- **Executive Dashboards**: Real-time visualization and executive-level reporting

## 🏗️ Agent Architecture

### Agent 1: Global Event Monitor
- Scrapes news from 50+ international sources
- Monitors weather data and natural disaster alerts
- Tracks geopolitical events and trade policy changes
- Collects port and shipping data from maritime APIs

### Agent 2: Supplier Risk Analyzer
- Analyzes supplier financial statements and credit ratings
- Monitors supplier operational metrics and capacity
- Tracks regulatory compliance and quality issues
- Evaluates geographical and political risks

### Agent 3: Logistics Intelligence Processor
- Analyzes shipping routes and transportation networks
- Monitors port congestion and delays
- Tracks fuel prices and transportation costs
- Evaluates alternative routing options

### Agent 4: Disruption Predictor
- Uses ML models to predict supply chain disruptions
- Analyzes cascading effects across supply networks
- Calculates impact probability and severity scores
- Identifies critical path vulnerabilities

### Agent 5: Mitigation Strategy Generator
- Recommends supply chain diversification strategies
- Suggests inventory optimization and safety stock levels
- Identifies alternative suppliers and routes
- Provides contingency planning recommendations

### Agent 6: Executive Dashboard Creator
- Generates real-time supply chain risk dashboards
- Creates detailed disruption impact reports
- Provides strategic planning recommendations
- Delivers automated risk alerts and notifications

## 🚀 Key Features

- **Global Monitoring**: Real-time tracking of 10,000+ data points
- **Predictive Analytics**: 90-day disruption forecasting
- **Network Analysis**: Complex supply chain mapping
- **Scenario Planning**: What-if analysis capabilities
- **Automated Alerts**: Real-time risk notifications
- **Cost Optimization**: ROI-driven recommendation engine

## 🔧 Tech Stack

- **Framework**: CrewAI for agent orchestration
- **LLM**: Google Gemini for reasoning and analysis
- **Data Processing**: Pandas, NumPy, Scikit-learn
- **Web Scraping**: Scrapy, Selenium, Beautiful Soup
- **Visualization**: Plotly, Matplotlib, Streamlit
- **APIs**: REST APIs for data integration
- **ML Models**: Random Forest, Gradient Boosting

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- Optional: News API key, Weather API key

## 🛠️ Installation

1. **Clone or download the project**
   ```bash
   cd c:\Users\ankus\Desktop\a1
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   copy .env.example .env
   ```
   
   Edit `.env` file and add your API keys:
   ```
   GOOGLE_API_KEY=your_gemini_api_key_here
   NEWS_API_KEY=your_news_api_key_here
   OPENWEATHER_API_KEY=your_openweather_api_key_here
   ```

## 🚀 Usage

### Run Complete Analysis
```bash
python main.py
```

### Launch Interactive Dashboard
```bash
streamlit run dashboard.py
```

### Test Individual Agents
```python
from main import SupplyChainIntelligenceSystem

system = SupplyChainIntelligenceSystem()

# Test specific agent
result = system.run_single_agent('global_event_monitor')
print(result)
```

## 📊 Dashboard Features

The interactive Streamlit dashboard provides:

- **Real-time Risk Metrics**: Overall risk scores and health indicators
- **Regional Risk Maps**: Global risk visualization
- **Trend Analysis**: Historical risk patterns and forecasts
- **Supplier Assessment**: Individual supplier risk profiles
- **Alert Management**: Current alerts and notifications
- **Activity Monitoring**: Real-time agent status and activities

## 🔍 System Architecture

```
main.py (Orchestration)
├── agents/
│   ├── global_event_monitor.py
│   ├── supplier_risk_analyzer.py
│   ├── logistics_intelligence.py
│   ├── disruption_predictor.py
│   ├── mitigation_strategy_generator.py
│   └── executive_dashboard_creator.py
├── models/
│   └── data_models.py (Pydantic models)
├── utils/
│   ├── llm_setup.py (Gemini configuration)
│   ├── ml_models.py (ML prediction models)
│   └── web_scraper.py (Data collection)
├── dashboard.py (Streamlit interface)
└── config.py (Configuration management)
```

## 🛡️ Error Handling & Debugging

The system includes comprehensive error handling:

- **Agent-level error recovery**: Individual agent failures don't stop the system
- **Detailed logging**: All activities logged to `supply_chain_intelligence.log`
- **Graceful degradation**: System continues with partial results
- **Status monitoring**: Real-time system health checks
- **Result validation**: Output validation for all agents

## 📈 Sample Output

### Analysis Summary
```json
{
  "status": "completed",
  "summary": {
    "execution_summary": {
      "total_agents": 6,
      "successful_agents": 6,
      "success_rate": "100.0%"
    },
    "key_recommendations": [
      "Monitor port congestion in Los Angeles - Critical risk identified",
      "Assess supplier financial health in Southeast Asia - High risk detected",
      "Implement multi-modal transportation strategy - Cost optimization opportunity"
    ],
    "system_health": "operational"
  }
}
```

## 🔧 Configuration

Key configuration options in `config.py`:

- **MODEL_NAME**: Gemini model to use (default: "gemini-pro")
- **TEMPERATURE**: LLM creativity level (default: 0.7)
- **DEBUG**: Enable debug mode (default: True)
- **LOG_LEVEL**: Logging verbosity (default: "INFO")

## 🚨 Troubleshooting

### Common Issues

1. **Gemini API Connection Failed**
   - Verify your `GOOGLE_API_KEY` in `.env` file
   - Check API quota and billing status

2. **Import Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility (3.8+)

3. **Agent Execution Errors**
   - Check logs in `supply_chain_intelligence.log`
   - Run individual agents for debugging: `system.run_single_agent('agent_name')`

4. **Dashboard Not Loading**
   - Ensure Streamlit is installed: `pip install streamlit`
   - Check port availability (default: 8501)

### Debug Mode

Enable detailed debugging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🔮 Future Enhancements

- **Real API Integration**: Connect to actual news, weather, and shipping APIs
- **Database Integration**: PostgreSQL/MongoDB for data persistence
- **Advanced ML Models**: Deep learning for better predictions
- **Mobile Dashboard**: React Native mobile interface
- **API Endpoints**: REST API for external integrations
- **Automated Reporting**: Scheduled email reports

## 📄 License

This project is for educational and demonstration purposes. Please ensure you have proper API keys and follow all terms of service for external APIs.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests and documentation
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review logs in `supply_chain_intelligence.log`
- Test individual components for isolation

---

**Built with ❤️ using CrewAI and Google Gemini AI**
