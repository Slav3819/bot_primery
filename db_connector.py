import datetime
import psycopg2
import paramiko
import config

from sshtunnel import SSHTunnelForwarder

# Временный фикс для совместимости
if not hasattr(paramiko, 'DSSKey'):
    paramiko.DSSKey = paramiko.RSAKey

# Создаем туннель
ssh_tunnel = SSHTunnelForwarder(
    ssh_address_or_host= config.SSH_ADDRES_OR_HOST,
    ssh_username= config.SSH_USERNAME,
    ssh_password= config.SSH_PASSWORD,
    remote_bind_address=(config.REMOTE_BIND_ADDRES, int(config.REMOTE_BIND_ADDRES_HOST)),
    ssh_private_key=None,
)

try:
    # Запускаем туннель
    ssh_tunnel.start()
    print(f"SSH tunnel started on local port: {ssh_tunnel.local_bind_port}")

    # Только после успешного запуска используем порт
    port = ssh_tunnel.local_bind_port
    print(f"Using local port: {port}")


    name_table = 'save_primery'

    connect = psycopg2.connect(
        # # --- remote ubuntu pc ---
        host=config.CONNECT_HOST,
        port=ssh_tunnel.local_bind_port,
        database=config.CONNECT_DATABASE,
        user=config.CONNECT_USER,
        password=config.CONNECT_PASSWORD)

    cursor = connect.cursor()

except Exception as e:
    print(f"Error starting SSH tunnel: {e}")
# finally:
#     if ssh_tunnel.is_active:
#         ssh_tunnel.stop()
#         print("SSH tunnel")

def save_marks(message, mark):
    sql = f'''SELECT * FROM {name_table}'''
    cursor.execute(sql)
    records = cursor.fetchall()
    key = 0
    for row in records:
        if row[3] == str(message.from_user.id):
            key = 1
    cursor.execute(f"""INSERT INTO {name_table} (pr_dt, pr_marks, pr_id_user, pr_name_user) VALUES ('{datetime.datetime.now()}', {int(mark)}, '{message.from_user.id}', '{message.from_user.username}')""")
    connect.commit()
    return key


def statistic(message):
    sql = f'''SELECT * FROM {name_table}'''
    cursor.execute(sql)
    records = cursor.fetchall()
    res = 0
    count = 0
    for row in records:
        if row[3] == str(message.from_user.id):
            count += 1
            res += row[2]

    return res, count

def statistics(user_id):
    sql = f'''SELECT * FROM {name_table}'''
    cursor.execute(sql)
    records = cursor.fetchall()
    res = 0
    count = 0
    for row in records:
        if row[3] == str(user_id):
            count += 1
            res += row[2]
    return res, count

def delete_statistic(message):
    cursor.execute(f"""DELETE FROM {name_table} WHERE pr_id_user='{message.from_user.id}'""")
    connect.commit()
