import os
import pandas as pd
import numpy as np

def generate_data():
    os.makedirs("/Users/harrydinh/Repository/Sharing/NotebookLMxGoogleColabxAntigravity/data", exist_ok=True)
    
    # 1. Generate client_usage.csv
    clients_data = {
        "client_id": [f"LGC_{i:03d}" for i in range(1, 11)],
        "client_name": [
            "An Dong Fashion",
            "Viet Hoa Electronics",
            "Saigon Seafood",
            "Binh Duong Furniture",
            "Dong Nai Shoes",
            "Mekong Rice",
            "Hanoi Pharma",
            "Tay Nguyen Coffee",
            "Vinh Long Fruit",
            "Da Nang Steel"
        ],
        "contact_email": [
            "operations@andong.com",
            "logistics@viethoa.vn",
            "shipping@saigonseafood.com.vn",
            "supplychain@bdfurniture.com",
            "logistics@dongnaishoes.vn",
            "shipping@mekongrice.com.vn",
            "distrib@hanoipharma.vn",
            "supply@taynguyencoffee.com",
            "logistics@vinhlongfruit.com",
            "transport@danangsteel.vn"
        ],
        "monthly_shipments": [150, 320, 90, 210, 450, 80, 110, 280, 60, 130],
        "failed_shipments": [4, 15, 12, 2, 22, 1, 9, 3, 6, 2],
        "on_time_delivery_rate": [0.88, 0.81, 0.72, 0.96, 0.84, 0.94, 0.78, 0.92, 0.70, 0.95],
        "contract_status": ["Active", "Active", "Active", "Active", "Active", "Active", "Active", "Active", "Active", "Active"]
    }
    
    df_clients = pd.DataFrame(clients_data)
    df_clients.to_csv("/Users/harrydinh/Repository/Sharing/NotebookLMxGoogleColabxAntigravity/data/client_usage.csv", index=False)
    print("Generated client_usage.csv")
    
    # 2. Generate shipment_feedback.csv
    # Sample comments for positive, negative, and neutral sentiment
    positive_comments = [
        "Giao hàng nhanh, dịch vụ rất tốt, tài xế thân thiện.",
        "On time delivery. Goods arrived in perfect condition.",
        "Hài lòng với dịch vụ vận chuyển lần này.",
        "Very fast delivery, no issues at all.",
        "Giao hàng đúng hạn, đóng gói cẩn thận.",
        "Good job, keep it up!",
        "Dịch vụ chuyên nghiệp, sẽ tiếp tục ủng hộ.",
        "Fast shipment, polite delivery driver.",
        "Hàng hóa nguyên vẹn, thời gian giao hàng rất nhanh."
    ]
    
    negative_comments = [
        "Hàng bị móp méo hộp, giao hàng chậm trễ 4 ngày làm ảnh hưởng sản xuất.",
        "Delay 5 days. Box was wet and damaged. Very disappointed.",
        "Giao hàng quá trễ so với SLA cam kết. Dịch vụ rất tệ.",
        "Shipment delayed and customer support was unhelpful.",
        "Hàng hóa bị bể vỡ do đóng gói cẩu thả. Giao hàng chậm.",
        "Terrible experience, shipment delayed for a week.",
        "Thất lạc hàng hóa mà không có thông báo. Quá thất vọng.",
        "Giao chậm trễ, thùng carton bị rách.",
        "Tài xế giao hàng thái độ kém, trễ hạn giao hàng 3 ngày."
    ]
    
    neutral_comments = [
        "Hàng giao đúng hạn nhưng thùng hơi bám bụi.",
        "Delivery was fine, package okay.",
        "Giao hàng bình thường, không có gì nổi bật.",
        "Neutral experience, standard transit times.",
        "Hàng đến nơi an toàn nhưng không nhanh như mong đợi."
    ]
    
    feedback_rows = []
    shipment_counter = 10001
    
    # Generate around 10 feedbacks per client to have 100 records
    np.random.seed(42)
    for index, row in df_clients.iterrows():
        client_id = row["client_id"]
        # High churn risk clients (LGC_002, LGC_003, LGC_005, LGC_007, LGC_009) get more negative reviews
        is_high_risk = row["on_time_delivery_rate"] < 0.85 or (row["failed_shipments"] / row["monthly_shipments"] > 0.05)
        
        for _ in range(10):
            shipment_id = f"SHP_{shipment_counter}"
            shipment_counter += 1
            
            if is_high_risk:
                # 70% negative, 20% neutral, 10% positive
                choice = np.random.choice(["neg", "neu", "pos"], p=[0.7, 0.2, 0.1])
            else:
                # 70% positive, 20% neutral, 10% negative
                choice = np.random.choice(["pos", "neu", "neg"], p=[0.7, 0.2, 0.1])
                
            if choice == "pos":
                rating = np.random.choice([4, 5])
                delay_days = np.random.choice([0, 1])
                feedback_text = np.random.choice(positive_comments)
            elif choice == "neu":
                rating = 3
                delay_days = np.random.choice([1, 2])
                feedback_text = np.random.choice(neutral_comments)
            else:
                rating = np.random.choice([1, 2])
                delay_days = np.random.choice([3, 4, 5, 7])
                feedback_text = np.random.choice(negative_comments)
            
            feedback_rows.append({
                "shipment_id": shipment_id,
                "client_id": client_id,
                "rating": rating,
                "delay_days": delay_days,
                "feedback_text": feedback_text
            })
            
    # Inject intentional anomalies
    # Anomaly A: Out-of-bounds ratings (-99)
    feedback_rows[5]["rating"] = -99
    feedback_rows[15]["rating"] = 99
    
    # Anomaly B: Null ratings
    feedback_rows[25]["rating"] = np.nan
    
    # Anomaly C: Negative delay days (e.g. -2 days delivery, physically impossible)
    feedback_rows[35]["delay_days"] = -2
    feedback_rows[45]["delay_days"] = -5
    
    # Anomaly D: Missing text feedback (NaN)
    feedback_rows[55]["feedback_text"] = np.nan
    
    df_feedback = pd.DataFrame(feedback_rows)
    df_feedback.to_csv("/Users/harrydinh/Repository/Sharing/NotebookLMxGoogleColabxAntigravity/data/shipment_feedback.csv", index=False)
    print("Generated shipment_feedback.csv with anomalies")

if __name__ == "__main__":
    generate_data()
