import os
import matplotlib.pyplot as plt
import csv

# --- File type categories ---
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".rtf", ".odt"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm", ".m4v", ".3gp"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma", ".aiff"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z", ".bz2", ".xz"],
    "Programs": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js", ".php", ".json", ".xml"],
    "Spreadsheets": [".csv", ".xls", ".xlsx", ".ods"],
    "Presentations": [".ppt", ".pptx", ".key", ".odp"],
}

def get_file_type_counts(target_folder):
    type_counts = {cat: 0 for cat in FILE_CATEGORIES}
    type_counts["Others"] = 0
    for root, dirs, files in os.walk(target_folder):
        for filename in files:
            if filename.startswith('.'):
                continue
            _, ext = os.path.splitext(filename)
            ext = ext.lower()
            matched = False
            for cat, extensions in FILE_CATEGORIES.items():
                if ext in extensions:
                    type_counts[cat] += 1
                    matched = True
                    break
            if not matched:
                type_counts["Others"] += 1
    return type_counts

def plot_pie_chart(type_counts):
    labels = []
    sizes = []
    for cat, count in type_counts.items():
        if count > 0:
            labels.append(cat)
            sizes.append(count)
    plt.figure(figsize=(8,8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title("Distribution of File Types in Folder")
    plt.axis('equal')
    plt.show()

def plot_bar_chart(type_counts):
    labels = [cat for cat, count in type_counts.items() if count > 0]
    sizes = [count for count in type_counts.values() if count > 0]
    plt.figure(figsize=(12,6))
    plt.bar(labels, sizes, color='skyblue')
    plt.xlabel('File Type')
    plt.ylabel('Number of Files')
    plt.title('File Type Count in the Folder')
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

def export_counts_to_csv(type_counts, output_path):
    with open(output_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['File Type', 'Count'])
        for cat, count in type_counts.items():
            writer.writerow([cat, count])

def get_largest_files(target_folder, n=10):
    files_data = []
    for root, dirs, files in os.walk(target_folder):
        for filename in files:
            file_path = os.path.join(root, filename)
            try:
                size = os.path.getsize(file_path)
                files_data.append((filename, size, file_path))
            except Exception as e:
                pass
    files_data.sort(key=lambda x: x[1], reverse=True)
    return files_data[:n]

def print_markdown_table(type_counts):
    print("| File Type    | Count |")
    print("|--------------|-------|")
    for cat, count in type_counts.items():
        print(f"| {cat:<12} | {count:<5} |")

# --- Run script ---
target_folder = input("Enter the path to the folder: ").strip()

type_counts = get_file_type_counts(target_folder)
print("File type counts:")
for k, v in type_counts.items():
    print(f"{k}: {v}")

plot_pie_chart(type_counts)
plot_bar_chart(type_counts)
export_counts_to_csv(type_counts, 'file_type_counts.csv')
print("Counts exported to file_type_counts.csv")

top_files = get_largest_files(target_folder)
print("Top 10 largest files:")
for name, size, path in top_files:
    print(f"{name} - {size/1024:.2f} KB - {path}")

print_markdown_table(type_counts)
