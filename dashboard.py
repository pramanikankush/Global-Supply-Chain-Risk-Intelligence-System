import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import json
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class SupplyChainDashboard:
    def __init__(self):
        self.setup_page_config()
        
    def setup_page_config(self):
        """Configure Streamlit page settings"""
        st.set_page_config(
            page_title="Supply Chain Risk Intelligence",
            page_icon="🌐",
            layout="wide",
            initial_sidebar_state="expanded"
        )
        
    def create_risk_gauge(self, risk_score: float, title: str) -> go.Figure:
        """Create a risk gauge chart"""
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = risk_score,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': title},
            delta = {'reference': 5.0},
            gauge = {
                'axis': {'range': [None, 10]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 3], 'color': "lightgreen"},
                    {'range': [3, 6], 'color': "yellow"},
                    {'range': [6, 8], 'color': "orange"},
                    {'range': [8, 10], 'color': "red"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 8
                }
            }
        ))
        fig.update_layout(height=300)
        return fig
    
    def create_regional_risk_map(self, regional_data: dict) -> go.Figure:
        """Create regional risk heatmap"""
        regions = list(regional_data.keys())
        risk_scores = list(regional_data.values())
        
        fig = go.Figure(data=go.Choropleth(
            locations=['US', 'CN', 'DE', 'MX', 'SA', 'EG'],  # ISO country codes
            z=risk_scores,
            text=regions,
            colorscale='RdYlGn_r',
            reversescale=False,
            marker_line_color='darkgray',
            marker_line_width=0.5,
            colorbar_title="Risk Score"
        ))
        
        fig.update_layout(
            title_text='Global Supply Chain Risk by Region',
            geo=dict(
                showframe=False,
                showcoastlines=True,
                projection_type='equirectangular'
            ),
            height=400
        )
        return fig
    
    def create_trend_chart(self, trend_data: dict) -> go.Figure:
        """Create risk trend chart"""
        dates = pd.to_datetime(trend_data['dates'])
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Risk Score Trend', 'Alert Count Trend'),
            vertical_spacing=0.1
        )
        
        # Risk score trend
        fig.add_trace(
            go.Scatter(
                x=dates,
                y=trend_data['risk_score_trend'],
                mode='lines+markers',
                name='Risk Score',
                line=dict(color='red', width=3)
            ),
            row=1, col=1
        )
        
        # Alert count trend
        fig.add_trace(
            go.Bar(
                x=dates,
                y=trend_data['alert_count_trend'],
                name='Alert Count',
                marker_color='orange'
            ),
            row=2, col=1
        )
        
        fig.update_layout(height=500, showlegend=False)
        return fig
    
    def create_supplier_risk_chart(self) -> go.Figure:
        """Create supplier risk distribution chart"""
        # Mock supplier data
        suppliers = ['Supplier A', 'Supplier B', 'Supplier C', 'Supplier D', 'Supplier E']
        risk_scores = [8.2, 6.5, 4.1, 7.8, 5.3]
        regions = ['Asia', 'Europe', 'Americas', 'Asia', 'Europe']
        
        fig = px.scatter(
            x=suppliers,
            y=risk_scores,
            color=regions,
            size=[abs(score-5)*20 for score in risk_scores],
            title="Supplier Risk Assessment",
            labels={'x': 'Suppliers', 'y': 'Risk Score'}
        )
        
        # Add risk threshold lines
        fig.add_hline(y=8, line_dash="dash", line_color="red", annotation_text="Critical Threshold")
        fig.add_hline(y=6, line_dash="dash", line_color="orange", annotation_text="High Risk Threshold")
        
        fig.update_layout(height=400)
        return fig
    
    def render_main_dashboard(self):
        """Render the main dashboard"""
        st.title("🌐 Global Supply Chain Risk Intelligence System")
        st.markdown("---")
        
        # Mock dashboard data
        dashboard_data = {
            'overview_metrics': {
                'total_suppliers': 156,
                'active_routes': 34,
                'current_alerts': 8,
                'avg_risk_score': 6.2,
                'supply_chain_health_score': 78.5,
                'cost_optimization_potential': 12.3
            },
            'regional_risk_breakdown': {
                'North America': 4.8,
                'Asia Pacific': 7.2,
                'Europe': 5.1,
                'Latin America': 6.9,
                'Middle East': 8.1,
                'Africa': 7.8
            },
            'trend_data': {
                'risk_score_trend': [6.8, 6.5, 6.7, 6.2, 6.0, 6.2],
                'alert_count_trend': [12, 10, 15, 8, 6, 8],
                'dates': ['2024-01-01', '2024-01-08', '2024-01-15', '2024-01-22', '2024-01-29', '2024-02-05']
            }
        }
        
        # Key Metrics Row
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        
        with col1:
            st.metric("Total Suppliers", dashboard_data['overview_metrics']['total_suppliers'], delta=3)
        with col2:
            st.metric("Active Routes", dashboard_data['overview_metrics']['active_routes'], delta=-2)
        with col3:
            st.metric("Current Alerts", dashboard_data['overview_metrics']['current_alerts'], delta=-4)
        with col4:
            st.metric("Avg Risk Score", f"{dashboard_data['overview_metrics']['avg_risk_score']:.1f}", delta=-0.3)
        with col5:
            st.metric("Health Score", f"{dashboard_data['overview_metrics']['supply_chain_health_score']:.1f}%", delta=2.1)
        with col6:
            st.metric("Cost Optimization", f"{dashboard_data['overview_metrics']['cost_optimization_potential']:.1f}%", delta=1.2)
        
        st.markdown("---")
        
        # Charts Row 1
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(
                self.create_risk_gauge(dashboard_data['overview_metrics']['avg_risk_score'], "Overall Risk Score"),
                use_container_width=True
            )
        
        with col2:
            st.plotly_chart(
                self.create_regional_risk_map(dashboard_data['regional_risk_breakdown']),
                use_container_width=True
            )
        
        # Charts Row 2
        col1, col2 = st.columns(2)
        
        with col1:
            st.plotly_chart(
                self.create_trend_chart(dashboard_data['trend_data']),
                use_container_width=True
            )
        
        with col2:
            st.plotly_chart(
                self.create_supplier_risk_chart(),
                use_container_width=True
            )
        
        # Alerts Section
        st.markdown("## 🚨 Current Alerts")
        alerts_data = [
            {"Alert": "Port Congestion - Los Angeles", "Severity": "Critical", "Impact": "High", "ETA": "2 days"},
            {"Alert": "Supplier Risk - Southeast Asia", "Severity": "High", "Impact": "Medium", "ETA": "5 days"},
            {"Alert": "Weather Disruption - Atlantic", "Severity": "Medium", "Impact": "Low", "ETA": "1 day"},
            {"Alert": "Fuel Price Volatility", "Severity": "Medium", "Impact": "Medium", "ETA": "Ongoing"}
        ]
        
        alerts_df = pd.DataFrame(alerts_data)
        st.dataframe(alerts_df, use_container_width=True)
        
        # Recent Activities
        st.markdown("## 📊 Recent Activities")
        activities = [
            f"🔍 {datetime.now().strftime('%H:%M')} - Global Event Monitor completed scan of 50+ news sources",
            f"📈 {(datetime.now() - timedelta(minutes=15)).strftime('%H:%M')} - Supplier Risk Analyzer updated risk scores for 12 suppliers",
            f"🚢 {(datetime.now() - timedelta(minutes=30)).strftime('%H:%M')} - Logistics Intelligence detected congestion at 3 major ports",
            f"🎯 {(datetime.now() - timedelta(minutes=45)).strftime('%H:%M')} - Disruption Predictor identified 2 high-probability risks",
            f"💡 {(datetime.now() - timedelta(hours=1)).strftime('%H:%M')} - Mitigation Strategy Generator created 3 new contingency plans"
        ]
        
        for activity in activities:
            st.write(activity)
    
    def render_sidebar(self):
        """Render the sidebar with controls"""
        st.sidebar.title("🎛️ Control Panel")
        
        # Agent Status
        st.sidebar.markdown("### Agent Status")
        agents = [
            ("Global Event Monitor", "🟢", "Active"),
            ("Supplier Risk Analyzer", "🟢", "Active"),
            ("Logistics Intelligence", "🟢", "Active"),
            ("Disruption Predictor", "🟢", "Active"),
            ("Mitigation Strategy", "🟢", "Active"),
            ("Dashboard Creator", "🟢", "Active")
        ]
        
        for name, status, state in agents:
            st.sidebar.write(f"{status} {name}: {state}")
        
        st.sidebar.markdown("---")
        
        # Refresh Controls
        st.sidebar.markdown("### Refresh Controls")
        if st.sidebar.button("🔄 Refresh All Data"):
            st.sidebar.success("Data refresh initiated...")
        
        if st.sidebar.button("🚨 Run Risk Assessment"):
            st.sidebar.success("Risk assessment started...")
        
        if st.sidebar.button("📊 Generate Report"):
            st.sidebar.success("Report generation initiated...")
        
        st.sidebar.markdown("---")
        
        # Settings
        st.sidebar.markdown("### Settings")
        auto_refresh = st.sidebar.checkbox("Auto Refresh (5 min)", value=True)
        alert_threshold = st.sidebar.slider("Alert Threshold", 1, 10, 7)
        
        st.sidebar.markdown("---")
        st.sidebar.markdown("### System Info")
        st.sidebar.write(f"Last Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        st.sidebar.write("Status: ✅ All Systems Operational")
    
    def run(self):
        """Run the dashboard application"""
        self.render_sidebar()
        self.render_main_dashboard()

def main():
    """Main function to run the dashboard"""
    dashboard = SupplyChainDashboard()
    dashboard.run()

if __name__ == "__main__":
    main()
