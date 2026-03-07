# ⚡ Smart Energy System

A comprehensive energy monitoring and optimization dashboard built with Streamlit. This application enables users to track, analyze, and predict energy consumption across different rooms, with features for bill estimation, data visualization, and intelligent usage alerts.

## 🌟 Features

### User Management
- **Role-Based Access Control**: Separate login for Admin and User roles
- **Secure Authentication**: Password-protected access
- **Session Management**: Persistent user sessions

### Energy Monitoring
- **Real-Time Data Tracking**: Monitor energy consumption across multiple rooms
- **Room-Wise Analysis**: Filter and analyze energy usage by specific rooms
- **Daily Consumption Trends**: Line charts showing daily energy patterns
- **Monthly Summary Reports**: Aggregate monthly consumption data

### Data Visualization
- **Interactive Pie Charts**: Room-wise energy consumption distribution
- **Bar Charts**: Comparative analysis of room consumption
- **Line Charts**: Daily trends and prediction visualization
- **Dynamic Filtering**: Filter data by room selection

### Predictive Analytics
- **Machine Learning Predictions**: Linear regression model to predict next-day energy consumption
- **Trend Analysis**: Historical data analysis for future insights
- **Smart Alerts**: Automated notifications for abnormal energy usage patterns

### Bill Management
- **Cost Estimation**: Calculate electricity bills based on consumption
- **Customizable Rates**: Admin can set cost per unit
- **Monthly Bill Summary**: Comprehensive monthly cost breakdown
- **Export Options**: Download bills in CSV format

### Reporting
- **PDF Report Generation**: Complete energy consumption reports
- **CSV Exports**: Downloadable monthly bill summaries
- **Detailed Room Analysis**: Break down consumption by room and time period

### Smart Alert System
- **High Usage Detection**: Automatic alerts for consumption above threshold
- **Safety Monitoring**: Real-time monitoring of energy usage patterns
- **Threshold-Based Alerts**: Configurable alert limits (20% above average)

## 🛠️ Tech Stack

- **Frontend Framework**: [Streamlit](https://streamlit.io/) - Interactive web application framework
- **Data Processing**: [Pandas](https://pandas.pydata.org/) - Data manipulation and analysis
- **Machine Learning**: [Scikit-learn](https://scikit-learn.org/) - Linear regression for predictions
- **Visualization**: [Matplotlib](https://matplotlib.org/) - Charts and graphs
- **Database**: [SQLite](https://www.sqlite.org/) - User and bill management
- **Security**: [Bcrypt](https://pypi.org/project/bcrypt/) - Password hashing
- **PDF Generation**: [ReportLab](https://www.reportlab.com/) - PDF report creation
- **Data Storage**: CSV files for energy consumption data

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Smart_Energy_System
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install required dependencies**
   ```bash
   pip install streamlit pandas matplotlib scikit-learn numpy reportlab bcrypt
   ```

4. **Verify data files**
   Ensure `data/energy_data.csv` exists and contains energy consumption data

## 💻 Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Access the dashboard**
   - The application will open in your default web browser
   - Default URL: `http://localhost:8501`

3. **Login Credentials**
   - **Admin Login**:
     - Password: `admin123`
     - Capabilities: Set cost per unit, full access to all features
   
   - **User Login**:
     - Password: `user123`
     - Capabilities: View consumption, download reports, analyze data

4. **Navigate the Dashboard**
   - Select rooms from the sidebar filter
   - View real-time consumption metrics
   - Check prediction for next-day consumption
   - Download monthly bills and complete reports
   - Monitor smart alerts for high usage

## 📁 Project Structure

```
Smart_Energy_System/
├── app.py                      # Main Streamlit application
├── database.py                 # SQLite database operations and user management
├── assets/
│   └── style.css              # Custom CSS styling
├── data/
│   └── energy_data.csv        # Energy consumption dataset
├── utils/
│   ├── data_loader.py         # Data loading utilities (placeholder)
│   ├── model.py               # Machine learning model for predictions
│   └── visualization.py       # Visualization utilities (placeholder)
└── README.md                  # Project documentation
```

## 📊 Data Format

The energy data CSV file should follow this format:

```csv
date,room,units_consumed
2026-01-01,Hall,5
2026-01-01,Kitchen,3
2026-01-01,Bedroom1,4
```

**Required Columns:**
- `date`: Date in YYYY-MM-DD format
- `room`: Room name (e.g., Hall, Kitchen, Bedroom1, Bedroom2, Balcony)
- `units_consumed`: Energy consumption in units (numeric)

## 🔐 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT,
    role TEXT
)
```

### Bills Table
```sql
CREATE TABLE bills (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    room TEXT,
    month TEXT,
    units REAL,
    cost_per_unit REAL,
    total_bill REAL
)
```

## 📈 Key Features Explained

### Energy Prediction Model
The system uses Linear Regression to predict next-day energy consumption based on historical patterns:
- Converts dates to numerical values
- Trains on historical consumption data
- Predicts consumption for the next day
- Displays prediction with trend visualization

### Smart Alert System
Monitors energy usage and triggers alerts when:
- Daily consumption exceeds 120% of average
- Helps identify unusual patterns
- Promotes energy-saving behavior

### Bill Calculation
```
Total Bill = Total Units Consumed × Cost Per Unit
```
- Admins can modify cost per unit
- Real-time bill estimation
- Monthly aggregation for billing cycles

## 🎨 Customization

### Modify Cost Per Unit
Admin users can adjust electricity rates directly in the dashboard.

### Update Alert Threshold
Edit the threshold multiplier in `app.py`:
```python
threshold = average_consumption * 1.2  # Adjust 1.2 to desired percentage
```

### Add New Rooms
Simply add room data to `data/energy_data.csv` with the appropriate format.

## 🐛 Troubleshooting

**Issue: Module not found errors**
```bash
pip install --upgrade streamlit pandas matplotlib scikit-learn numpy reportlab bcrypt
```

**Issue: Database errors**
The SQLite database (`energy_system.db`) will be created automatically on first run. If issues persist, delete the file and restart the application.

**Issue: CSV file not found**
Ensure `data/energy_data.csv` exists with proper formatting.

## 🔮 Future Enhancements

- [ ] User registration system
- [ ] Email notifications for high usage alerts
- [ ] Integration with IoT devices for real-time monitoring
- [ ] Advanced ML models (LSTM for time-series forecasting)
- [ ] Multi-user household management
- [ ] Carbon footprint calculation
- [ ] Energy-saving recommendations based on usage patterns
- [ ] Mobile-responsive design improvements
- [ ] Export to Excel format
- [ ] Comparison with neighborhood averages

## 📝 License

This project is available for educational and personal use.

## 👨‍💻 Author

Developed as a smart energy monitoring solution to promote efficient energy consumption and cost management.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📧 Support

For support or queries, please open an issue in the repository.

---

**Note**: This is a demonstration/educational project. For production use, implement proper security measures including:
- Environment variables for passwords
- Database encryption
- Enhanced authentication mechanisms
- Input validation and sanitization
- Rate limiting and security headers
