from PyPDF2 import PdfMerger, PdfReader, PdfWriter

# -------- PDF Merge Function --------
def merge_pdfs(pdf_list, output_file):
    merger = PdfMerger()

    for pdf in pdf_list:
        merger.append(pdf)

    merger.write(output_file)
    merger.close()
    print(f"Merged PDF saved as: {output_file}")


# -------- PDF Split Function --------
def split_pdf(input_file):
    reader = PdfReader(input_file)

    for page_num in range(len(reader.pages)):
        writer = PdfWriter()
        writer.add_page(reader.pages[page_num])

        output_name = f"page_{page_num + 1}.pdf"
        with open(output_name, "wb") as output_pdf:
            writer.write(output_pdf)

        print(f"Created: {output_name}")


# -------- Main Menu --------
while True:
    print("\nPDF Merger & Splitter")
    print("1. Merge PDFs")
    print("2. Split PDF")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        files = input("Enter PDF file names separated by commas: ").split(",")
        files = [file.strip() for file in files]
        output = input("Enter output PDF name: ")
        merge_pdfs(files, output)

    elif choice == "2":
        file_name = input("Enter PDF file name to split: ")
        split_pdf(file_name)

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")