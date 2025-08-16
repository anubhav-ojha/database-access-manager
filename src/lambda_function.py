import os
import pymysql

def lambda_handler(event, context):
    # RDS connection info
    db_host = os.environ['DB_HOST']
    db_user = os.environ['DB_USER']
    db_password = os.environ['DB_PASSWORD']
    db_name = os.environ['DB_NAME']
    
    # Input (can come from event or env)
    target_user = event.get('target_user', os.environ.get('TARGET_USER'))
    action = event.get('action', os.environ.get('ACTION'))  # enable or disable

    # Connect to RDS
    conn = pymysql.connect(host=db_host, user=db_user, password=db_password, database=db_name)
    cursor = conn.cursor()

    if action == "disable":
        sql = f"ALTER USER '{target_user}'@'%' ACCOUNT LOCK;"
    elif action == "enable":
        sql = f"ALTER USER '{target_user}'@'%' ACCOUNT UNLOCK;"
    else:
        return {"status": "error", "message": "Invalid action. Use enable/disable"}
    
    try:
        cursor.execute(sql)
        conn.commit()
        return {"status": "success", "message": f"User {target_user} {action}d"}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        cursor.close()
        conn.close()
