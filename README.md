# 📊 Daikibo Telemetry Breakdown Analysis

## 🚀 Project Overview

This project analyzes industrial telemetry data collected from four global manufacturing facilities of Daikibo during May 2021. The objective was to identify the factory experiencing the highest number of machine breakdowns and determine which machine types were responsible for the majority of failures.

The analysis was performed using Power BI, transforming raw telemetry data into actionable business insights through interactive dashboards and visualizations.

---

## 🎯 Business Problem

Daikibo collected telemetry data from machines operating across four factories:

* Daikibo Factory Meiyo (Tokyo, Japan)
* Daikibo Factory Seiko (Osaka, Japan)
* Daikibo Berlin (Germany)
* Daikibo Shenzhen (China)

The client wanted answers to the following questions:

1. Which factory experienced the highest number of machine breakdowns?
2. Which machine types were responsible for the most breakdowns in that location?

---

## 📂 Dataset Information

The dataset contains telemetry messages generated every 10 minutes by multiple machine types operating across the four factories.

### Key Fields

* Factory Location
* Device Type
* Device ID
* Telemetry Status
* Temperature
* Operational Metrics

---

## 🛠 Tools & Technologies

* Power BI
* Power Query
* DAX
* Data Visualization
* Dashboard Design

---

## 📈 Analysis Performed

### Data Preparation

* Imported and cleaned telemetry data
* Validated machine status records
* Created DAX measures for breakdown analysis
* Filtered unhealthy machine events

### KPI Development

Created measures to track:

* Total Machine Breakdowns
* Breakdown Count by Factory
* Breakdown Count by Device Type

### Visualizations

* Machine Breakdowns by Factory Location
* Machine Breakdowns by Device Type
* KPI Cards
* Business Insight Summary

---

## 🔍 Key Findings

### Factory with Highest Breakdowns

**Daikibo Factory Seiko (Osaka, Japan)** recorded the highest number of machine breakdowns.

| Factory  | Breakdown Count |
| -------- | --------------: |
| Seiko    |              48 |
| Shenzhen |              42 |
| Meiyo    |              11 |
| Berlin   |               2 |

### Most Failure-Prone Machine

Within Daikibo Factory Seiko:

**LaserWelder** recorded the highest number of breakdown events.

| Device Type | Breakdown Count |
| ----------- | --------------: |
| LaserWelder |              48 |

---

## 💡 Business Insights

* Factory Seiko requires immediate operational review due to the highest failure frequency.
* LaserWelder machines appear to be a critical source of downtime.
* Preventive maintenance strategies should prioritize LaserWelder equipment.
* Berlin factory demonstrated the most stable operational performance.

---

## 📸 Dashboard Preview

*Add screenshots of your Power BI dashboard here.*

### Dashboard Components

* KPI Cards
* Breakdown Analysis by Factory
* Breakdown Analysis by Device Type
* Executive Summary Insights

---

## 📚 Skills Demonstrated

* Data Cleaning & Transformation
* Power BI Dashboard Development
* DAX Measure Creation
* Business Intelligence Reporting
* Root Cause Analysis
* Data Storytelling

---

## 👨‍💻 Author

**Mani Chandana**

Aspiring Data Analyst passionate about transforming data into actionable business insights through Power BI, SQL, Python, and data visualization.
