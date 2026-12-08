log_file = "example.log"

data_log = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}
trouble_message = {}

with open(log_file, 'r') as file:
    for kata in file:
        if kata.startswith("ERROR"):
            data_log["ERROR"] +=1
            
        if kata.startswith("INFO"):
            data_log["INFO"] += 1
            
        if kata.startswith("WARNING"):
            data_log["WARNING"] += 1
            
        level, pesan = kata.split(None, 1)
        pesan_bersih = pesan.strip()
        trouble_message[pesan_bersih] = trouble_message.get(pesan_bersih, 0) + 1
        

most_error = max(trouble_message, key=trouble_message.get)
most_error_values = max(trouble_message.values())
      
print(f"Total Logs  : {sum(data_log.values())}")
print(f"INFO        : {data_log['INFO']}")
print(f"ERROR       : {data_log['ERROR']}")
print(f"WARNING     : {data_log['WARNING']}")
print(f"\nmost frequent error:")
print(f"{most_error}:", most_error_values)