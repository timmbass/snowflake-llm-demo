import json
import pandas as pd
from pathlib import Path
from typing import Dict, Any, List, Optional
import datetime

class DataContext:
    """Manages mock data context to simulate a unified data cloud"""
    
    def __init__(self):
        self.data_dir = Path(__file__).parent / "mock_data"
        self.data_dir.mkdir(exist_ok=True)
        self._initialize_mock_data()
        
    def _initialize_mock_data(self):
        """Initialize mock datasets if they don't exist"""
        datasets = {
            "sales_data": self._create_sales_data,
            "customer_data": self._create_customer_data,
            "product_data": self._create_product_data,
            "market_data": self._create_market_data,
            "financial_data": self._create_financial_data
        }
        
        for dataset_name, create_func in datasets.items():
            csv_path = self.data_dir / f"{dataset_name}.csv"
            json_path = self.data_dir / f"{dataset_name}.json"
            
            if not csv_path.exists() or not json_path.exists():
                data = create_func()
                # Save as CSV
                data.to_csv(csv_path, index=False)
                # Save as JSON
                data.to_json(json_path, orient="records", indent=2)
    
    def _create_sales_data(self) -> pd.DataFrame:
        """Create mock sales data"""
        import numpy as np
        
        np.random.seed(42)
        dates = pd.date_range("2023-01-01", "2024-10-15", freq="D")
        
        data = []
        for date in dates:
            # Seasonal patterns
            base_sales = 10000 + 2000 * np.sin(2 * np.pi * date.dayofyear / 365)
            # Weekly patterns (higher on weekends)
            week_multiplier = 1.2 if date.weekday() >= 5 else 1.0
            # Random variation
            daily_sales = base_sales * week_multiplier * (0.8 + 0.4 * np.random.random())
            
            data.append({
                "date": date.strftime("%Y-%m-%d"),
                "sales_amount": round(daily_sales, 2),
                "orders_count": int(daily_sales / 150 + np.random.randint(-10, 10)),
                "region": np.random.choice(["North", "South", "East", "West"]),
                "product_category": np.random.choice(["Electronics", "Clothing", "Home", "Books", "Sports"]),
                "channel": np.random.choice(["Online", "Retail", "Partner"])
            })
        
        return pd.DataFrame(data)
    
    def _create_customer_data(self) -> pd.DataFrame:
        """Create mock customer data"""
        import numpy as np
        
        np.random.seed(42)
        customers = []
        
        for i in range(5000):
            age = np.random.randint(18, 75)
            income = np.random.normal(50000, 20000)
            income = max(25000, income)  # Minimum income
            
            customers.append({
                "customer_id": f"CUST_{i+1:05d}",
                "age": age,
                "gender": np.random.choice(["Male", "Female", "Other"]),
                "income": round(income, 2),
                "segment": self._determine_segment(age, income),
                "acquisition_channel": np.random.choice(["Social Media", "Search", "Referral", "Email", "Direct"]),
                "lifetime_value": round(np.random.normal(2500, 1000), 2),
                "churn_risk": np.random.choice(["Low", "Medium", "High"]),
                "last_purchase_date": (datetime.datetime.now() - datetime.timedelta(days=np.random.randint(1, 365))).strftime("%Y-%m-%d")
            })
        
        return pd.DataFrame(customers)
    
    def _determine_segment(self, age: int, income: float) -> str:
        """Determine customer segment based on age and income"""
        if age < 30 and income < 40000:
            return "Young Budget"
        elif age < 30 and income >= 40000:
            return "Young Professional"
        elif 30 <= age < 50 and income < 50000:
            return "Mid-Career Value"
        elif 30 <= age < 50 and income >= 50000:
            return "Mid-Career Premium"
        elif age >= 50 and income < 60000:
            return "Senior Value"
        else:
            return "Senior Premium"
    
    def _create_product_data(self) -> pd.DataFrame:
        """Create mock product data"""
        import numpy as np
        
        np.random.seed(42)
        products = []
        
        categories = {
            "Electronics": ["Smartphone", "Laptop", "Tablet", "Headphones", "Camera"],
            "Clothing": ["T-Shirt", "Jeans", "Dress", "Jacket", "Shoes"],
            "Home": ["Chair", "Table", "Lamp", "Rug", "Pillow"],
            "Books": ["Fiction", "Non-Fiction", "Technical", "Children", "Biography"],
            "Sports": ["Running Shoes", "Yoga Mat", "Weights", "Bicycle", "Tennis Racket"]
        }
        
        product_id = 1
        for category, items in categories.items():
            for item in items:
                for variant in range(np.random.randint(2, 6)):
                    price = np.random.uniform(10, 500)
                    cost = price * np.random.uniform(0.3, 0.7)
                    
                    products.append({
                        "product_id": f"PROD_{product_id:05d}",
                        "product_name": f"{item} {variant + 1}",
                        "category": category,
                        "price": round(price, 2),
                        "cost": round(cost, 2),
                        "margin": round(price - cost, 2),
                        "stock_quantity": np.random.randint(0, 1000),
                        "supplier": f"Supplier_{np.random.randint(1, 11)}",
                        "rating": round(np.random.uniform(3.0, 5.0), 1),
                        "reviews_count": np.random.randint(0, 500)
                    })
                    product_id += 1
        
        return pd.DataFrame(products)
    
    def _create_market_data(self) -> pd.DataFrame:
        """Create mock market data"""
        import numpy as np
        
        np.random.seed(42)
        market_data = []
        
        competitors = ["CompetitorA", "CompetitorB", "CompetitorC", "CompetitorD"]
        regions = ["North", "South", "East", "West"]
        
        for region in regions:
            for competitor in competitors:
                market_data.append({
                    "region": region,
                    "competitor": competitor,
                    "market_share": round(np.random.uniform(0.1, 0.3), 3),
                    "pricing_index": round(np.random.uniform(0.8, 1.2), 2),
                    "customer_satisfaction": round(np.random.uniform(3.0, 5.0), 1),
                    "brand_awareness": round(np.random.uniform(0.2, 0.8), 2),
                    "advertising_spend": round(np.random.uniform(50000, 500000), 2)
                })
        
        return pd.DataFrame(market_data)
    
    def _create_financial_data(self) -> pd.DataFrame:
        """Create mock financial data"""
        import numpy as np
        
        np.random.seed(42)
        financial_data = []
        
        # Monthly financial data for the last 2 years
        start_date = datetime.datetime(2022, 1, 1)
        for i in range(24):  # 24 months
            date = start_date + datetime.timedelta(days=i * 30)
            
            # Revenue with growth trend
            base_revenue = 500000 * (1 + 0.02) ** i  # 2% monthly growth
            revenue = base_revenue * np.random.uniform(0.9, 1.1)
            
            # Costs as percentage of revenue
            cogs = revenue * np.random.uniform(0.4, 0.6)
            operating_expenses = revenue * np.random.uniform(0.2, 0.35)
            
            financial_data.append({
                "month": date.strftime("%Y-%m"),
                "revenue": round(revenue, 2),
                "cost_of_goods_sold": round(cogs, 2),
                "operating_expenses": round(operating_expenses, 2),
                "gross_profit": round(revenue - cogs, 2),
                "net_profit": round(revenue - cogs - operating_expenses, 2),
                "cash_flow": round(revenue * np.random.uniform(0.8, 1.2), 2),
                "accounts_receivable": round(revenue * np.random.uniform(0.1, 0.3), 2)
            })
        
        return pd.DataFrame(financial_data)
    
    def get_available_datasets(self) -> List[str]:
        """Get list of available datasets"""
        return ["sales_data", "customer_data", "product_data", "market_data", "financial_data"]
    
    def get_dataset_info(self, dataset_name: str) -> Dict[str, Any]:
        """Get information about a specific dataset"""
        csv_path = self.data_dir / f"{dataset_name}.csv"
        
        if not csv_path.exists():
            return {"error": f"Dataset {dataset_name} not found"}
        
        try:
            df = pd.read_csv(csv_path)
            sample_data = df.head(3).to_dict("records")
            
            return {
                "data_type": "CSV/JSON",
                "record_count": len(df),
                "column_count": len(df.columns),
                "columns": list(df.columns),
                "sample_data": sample_data,
                "last_updated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        except Exception as e:
            return {"error": f"Error reading dataset: {str(e)}"}
    
    def get_context_for_datasets(self, dataset_names: List[str]) -> str:
        """Get formatted context string for selected datasets"""
        if not dataset_names:
            return "No datasets selected."
        
        context_parts = []
        
        for dataset_name in dataset_names:
            info = self.get_dataset_info(dataset_name)
            
            if "error" in info:
                context_parts.append(f"Dataset '{dataset_name}': {info['error']}")
                continue
            
            # Create a summary of the dataset
            context_parts.append(f"""
Dataset: {dataset_name}
- Records: {info['record_count']:,}
- Columns: {', '.join(info['columns'])}
- Sample Data: {json.dumps(info['sample_data'][:2], indent=2)}
""")
        
        return "\n".join(context_parts)
    
    def get_full_dataset(self, dataset_name: str) -> Optional[pd.DataFrame]:
        """Get the full dataset as a DataFrame"""
        csv_path = self.data_dir / f"{dataset_name}.csv"
        
        if not csv_path.exists():
            return None
        
        try:
            return pd.read_csv(csv_path)
        except Exception:
            return None
