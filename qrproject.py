import qrcode 
from PIL import Image

def read_qr_code():
    """Read and decode QR code from image file"""
    print("\n📖 QR Code Reader & Decoder")
    print("This will read QR codes from image files")
    print("-" * 40)
    
    # Get image filename from user
    image_path = input("Enter QR code image filename (e.g., my_qr.png): ").strip()
    if not image_path:
        print('No image entered kindly enter an image path you want to decode')
        return
    try:
        from PIL import Image
        from pyzbar import pyzbar
        
        print(f"🔄 Reading QR code from: {image_path}")
        import numpy as np
        image = Image.open(image_path)
        image_array = np.array(image)
        qr_codes = pyzbar.decode(image_array)
        if not qr_codes:
            print("❌ No QR codes found in this image!")
            print("Make sure the image contains a clear, readable QR code")
            return
        # Process each QR code found
        print(f"✅ Found {len(qr_codes)} QR code(s)!")
        print("=" * 50)
        
        results = []
        for i, qr_code in enumerate(qr_codes, 1):
            data = qr_code.data.decode("utf-8")
            qr_type = qr_code.type
            rect = qr_code.rect
            print(f"QR Code #{i}:")
            print(f"  📝 Type: {qr_type}")
            print(f"  🔤 Content: {data}")
            print(f"  📍 Position: x={rect.left}, y={rect.top}")
            print(f"  📏 Size: {rect.width}x{rect.height} pixels")
            print("-" * 30)
            results.append({"number": i,
            "type": qr_type,
            "data": data,
            'position': f"({rect.left}, {rect.top})",
            'size': f"{rect.width}x{rect.height}"
            })
        # Ask if user wants to save results
        save_choice = input(f"\n💾 Save results to text file? (y/n): ").lower()
        if save_choice == 'y':
            save_qr_results(results, image_path)
        return results
    except FileNotFoundError:
        print(f"❌ File not found: {image_path}")
        return None
    except Exception as e:
        print(f"❌ Error reading QR code: {e}")
        print("This might be due to:")
        print("  - Image file doesn't exist")
        print("  - Image format not supported")
        print("  - QR code is too blurry or damaged")
        return None
    
def bulk_read_qr_codes():
    """Read multiple QR code images at once"""
    print("\n📚 Bulk QR Code Reader")
    print("Enter image filenames one by one (type 'done' when finished):")
    print("-" * 40)
    
    image_files = []
    counter = 1
    while True:
        filename = input(f"image {counter}:").strip()
        if filename == "done":
            print("Exiting")
            break
        if filename:
            image_files.append(filename)
            print(f"Added {filename}")
            counter += 1
        else:
            print("Empty file skipping")
    if not image_files:
        print("❌ No image files entered!")
        return
    
    print(f"\n🔄 Reading {len(image_files)} QR code images...")
    print("=" * 60)
    
    all_results = []
    success_count = 0
    
    for i, image_file in enumerate(image_files, 1):
        print(f"\n[{i}/{len(image_files)}] Processing: {image_file}")
        import io
        import sys
        
        original_stdout = sys.stdout
        sys.stdout = io.StringIO()
        try:
            from pyzbar import pyzbar
            import numpy as np
            image = Image.open(image_file)
            image_array = np.array(image)
            
            if image_array is not None:
                qr_codes = pyzbar.decode(image_array)
                if qr_codes:
                    success_count += 1
                    for qr_code in qr_codes:
                        data = qr_code.data.decode("utf-8")
                        all_results.append({
                            'file': image_file,
                            'data': data,
                            'type': qr_code.type
                        })
                    sys.stdout = original_stdout
                    print(f"  ✅ Found QR code: {data[:50]}...")
                else:
                    sys.stdout = original_stdout
                    print(f"  ❌ No QR codes found")
            else:
                sys.stdout = original_stdout
                print(f"  ❌ Could not load image")
        except Exception as e:
           sys.stdout = original_stdout
           print(f"Unexpected error encountered as {e}")
   # Summary
    print("=" * 60)
    print(f"🎉 Bulk Reading Complete!")
    print(f"✅ Successfully read: {success_count}/{len(image_files)} images")
    print(f"📝 Total QR codes found: {len(all_results)}")
    if all_results:
       print("\n📋 All Results:")
       for i, result in enumerate(all_results, 1):
        print(f"{i}. {result['file']}: {result['data'][:60]}...")
        choice = input("Would you like to save those results y/n?") == "y"
        if choice:
            save_bulk_results(all_results)
def save_bulk_results(results):
    """Save bulk reading results"""
    filename = "bulk_qr_results.txt"
    
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(f"Bulk QR Code Reading Results\n")
            file.write(f"Total QR codes: {len(results)}\n")
            file.write(f"Date: {str(__import__('datetime').datetime.now())}\n")
            file.write("=" * 60 + "\n\n")
            
            for i, result in enumerate(results, 1):
                file.write(f"{i}. File: {result['file']}\n")
                file.write(f"   Type: {result['type']}\n")
                file.write(f"   Content: {result['data']}\n")
                file.write("-" * 40 + "\n")
        print(f"Results saved to {filename}")
    except Exception as e:
        print(f"Unexpected error encountered as {e}")

def save_qr_results(results, original_image):
    """Save QR code reading results to a text file"""
    filename = input("Enter filename for results (default: qr_results.txt): ").strip()
    if not filename:
        filename = "qr_results.txt"
    
    if not filename.endswith('.txt'):
        filename += '.txt'
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(f"QR Code Reading Results\n")
            file.write(f"Source Image: {original_image}\n")
            file.write(f"Date: {str(__import__('datetime').datetime.now())}\n")
            file.write("=" * 50 + "\n\n")
            for result in results:
                file.write(f"QR Code #{result['number']}:\n")
                file.write(f"Type: {result['type']}\n")
                file.write(f"Content: {result['data']}\n")
                file.write(f"Position: {result['position']}\n")
                file.write(f"Size: {result['size']}\n")
                file.write("-" * 30 + "\n")
            print(f"Results saved successfully to {filename}")
    except Exception as e:
        print(f"❌ Error saving results: {e}")

def generate_basic_qr(text, filename="my_qr.png"):
    qr = qrcode.QRCode(
    version = 1,
    box_size=10,
    border=5)
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="blue", back_color= "white")
    img.save(filename)
    print("QR code saved successfully")
    
def main_menu():
    """Complete menu with all features"""
    print("\n" + "="*55)
    print("🔳 COMPLETE QR CODE GENERATOR & READER v4.0")
    print("="*55)
    print("📝 GENERATION:")
    print("1. Generate Basic QR Code")
    print("2. Generate Custom QR Code")  
    print("3. Batch Generate QR Codes")
    print()
    print("📖 READING:")
    print("4. Read/Decode QR Code")
    print("5. Bulk Read QR Codes")
    print()
    print("6. Exit Program")
    print("-"*55)
    
def generate_batch():
    new_list = []
    counter = 1
    while True:
        text = input(f"Text {counter}: ").strip()
        
        if text.lower() == "done":
            break
            
        if text:  # Text is not empty
            new_list.append(text)
            counter += 1
            print(f"  ✅ Added: {text}")
        else:
            print("  ⚠️ Empty text, skipping...")
    
    # Check if user entered any texts (AFTER the while loop)
    if not new_list:
        print("❌ No text entered, returning to menu...")
        return
        
    # Ask for batch settings
    print(f"\n🎨 Batch Settings for {len(new_list)} QR codes:")
    use_custom = input("Use custom colors/sizes for all? (y/n): ").lower() == 'y'
    if use_custom:
        fill_color, back_color, box_size, border = get_custom_options()
    else:
        fill_color, back_color, box_size, border = "black", 'white', 10,5
    # Generate all QR codes
    print(f"\n🔄 Generating {len(new_list)} QR codes...")
    print("=" * 50)
    
    success_count = 0
    
    for i, text in enumerate(new_list, 1):
        filename = f"batch_qr_{i}.png"
        print(f"[{i}/{len(new_list)}] Creating: {text[:30]}...")  # Show first 30 chars
        if generate_custom(text, filename, fill_color, back_color, box_size, border):
            print("QRCode generated succes fully")
            successs_count += 1
        else:
            print(f"Failed to generate code for {filename}")
    # Summary
    print("=" * 50)
    print(f"🎉 Batch Complete!")
    print(f"✅ Successfully created: {success_count}/{len(new_list)} QR codes")
    print(f"📁 Files: batch_qr_1.png to batch_qr_{len(new_list)}.png")
        
        
        

def get_user_input():
    """Get text and filename from user"""
    print("Get user QRCode details")
    text = input("Enter the text you would like to use for the QR code:")
    filename = input("Enter the filename to store to QRCode image:")
    if not filename:
        filename = "my_qr.png"
    if not filename.endswith('.png'):
        filename = filename + ".png"
    return text, filename
def generate_custom(text, filename,fill_color="black", back_color="white" ,box_size=10, border=5):
    try:
        qr = qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_L,box_size=box_size, border=border)
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color=fill_color,back_color=back_color)
        img.save(filename)
        print(f"Custom QRCode saved as {filename}")
        return True
    except Exception as e:
        print(f"Error caught as {e}")
        return False
def get_custom_options():
    """Get customization preferences from user"""
    print("\n🎨 Customization Options:")
    print("Popular colors: red, blue, green, purple, orange, pink, yellow")
    print("Or use hex codes like: #FF0000 for red, #0066CC for blue")
    print()
    
    fill_color = input("QR code color (default: black): ").strip()
    if not fill_color:
        fill_color = "black"
    
    back_color = input("Background color (default: white): ").strip()
    if not back_color:
        back_color = "white"
    
    print("\nSize Options:")
    try:
        box_size = input("Box size - bigger = larger QR (default: 10): ").strip()
        box_size = int(box_size) if box_size else 10
        
        border = input("Border thickness (default: 5): ").strip()
        border = int(border) if border else 5
        
    except ValueError:
        print("⚠️ Invalid numbers entered, using defaults")
        box_size, border = 10, 5
    
    return fill_color, back_color, box_size, border
def main():
    """Main program that runs everything"""
    """Main program that runs everything"""
    print("🚀 Welcome to QR Code Generator v2.0!")
    print("🎨 Now with custom colors and sizes!")
    print("Generate QR codes from any text or URL")
    
    
    # Keep running until user chooses to exit
    while True:
        # Show menu
        main_menu()
        
        # Get user choice
        choice = input("Choose option (1 - 6...): ")
        
        if choice == "1":
            # Generate QR code
            text, filename = get_user_input()
            
            if text:  # Make sure user entered something
                generate_basic_qr(text, filename)
                print(f"🎉 Success! Your QR code is ready!")
            else:
                print("❌ Error: Please enter some text!")
        elif choice == "2":
            text, filename = get_user_input()
            fill_color, back_color, box_size, border = get_custom_options()  
            generate_custom(text, filename, fill_color, back_color, box_size, border)
        elif choice == "3":
            generate_batch()
        elif choice == "4":
            read_qr_code()
        elif choice == "5":
            bulk_read_qr_codes()
        elif choice == "6":
            print("\n👋 Thanks for using Complete QR Code Tool!")
            print("⭐ You can now create AND read QR codes!")
            break
        else:
            # Invalid choice
            print("❌ Invalid choice! Please choose from 1-6.")
        
        # Pause before showing menu again
        input("\nPress Enter to continue...")
    
if __name__ == "__main__":
    main()
