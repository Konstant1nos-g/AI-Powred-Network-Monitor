PROTOCOLS = ("TCP", "UDP", "ICMP", "DNS", "ARP")

LOG_FILE_NAME = "log.txt"
PROCESSED_LOG_FILE_NAME= "processed_log.txt"

NOTABLE_PROTOCOLS = ("ICMP", "ARP")
NOTABLE_PORTS = (":22", ":23", ":3389", ":4444")

def read_log_lines() -> list[str]:

    lines: list[str] = []

    with open(LOG_FILE_NAME, "r" , encoding = "utf-8") as file:
        for line in file:
            line = str(line.rstrip("\r\n"))
            lines.append(line)
            ##print(line)

    return lines

def count_protocols(lines: list[str]):
    counts = {i:0 for i in PROTOCOLS}
    counts["OTHER"] = 0

    for line in lines:
        flag:bool = False
        for i in PROTOCOLS:
            if i in line:
                counts[i] += 1
                flag = True
                break
        if not flag:
            counts["OTHER"] += 1

    return counts

def notable_action(lines: list[str]) -> list[str]:
    notable_lines:list[str] = []
    for line in lines:
        if( any(prot in line for prot in NOTABLE_PROTOCOLS) or any(port in line for port in NOTABLE_PORTS)):
            notable_lines.append(line)
    return notable_lines

def clear_log_file(filename: str) -> None:
    with open(filename, "w", encoding = "utf-8"):
        pass

def append_processed_log_file_ports_total(filename: str,total: str, ports: str):
    with open(filename, "a", encoding = "utf-8") as processed_file:
        processed_file.write(f"{total}\n{ports}\n")

def append_processed_log_file_notable(filename: str, notable: str = "",flag: bool = True):
    with open(filename, "a", encoding = "utf-8") as processed_file:
        if flag:
            processed_file.write(f"notable:{notable}\n")
        else:
            processed_file.write("notable:none")

def run_processor() -> None :
    lines = read_log_lines()
    total = "Total:" + str(len(lines))
    prots = count_protocols(lines)
    txtprots = ("Protocols: TCP: " + str(prots["TCP"]) +
                " UDP:" + str(prots["UDP"]) +
                " ICMP:" + str(prots["ICMP"]) +
                " DNS:" + str(prots["DNS"]) +
                " ARP:" + str(prots["ARP"]))

    clear_log_file(PROCESSED_LOG_FILE_NAME)

    append_processed_log_file_ports_total(PROCESSED_LOG_FILE_NAME, total, txtprots)

    notable_lines = notable_action(lines)

    if notable_lines:
        for note in notable_lines:
            append_processed_log_file_notable(PROCESSED_LOG_FILE_NAME,note)
    else:
        append_processed_log_file_notable(PROCESSED_LOG_FILE_NAME,flag = False)
