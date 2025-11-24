#!/usr/bin/env python3
"""
Image Format Converter - Modern GUI
Convert images between formats (PNG, JPEG, WEBP, GIF, BMP, TIFF, SVG)
Built with CustomTkinter for iOS-inspired design
"""

import os
import sys
import random
import threading
from pathlib import Path
from PIL import Image
import customtkinter as ctk
from tkinter import filedialog, messagebox

# Try to import cairosvg for SVG support (optional)
try:
    import cairosvg
    SVG_SUPPORT = True
except (ImportError, OSError) as e:
    SVG_SUPPORT = False
    SVG_ERROR_MSG = str(e)

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ImageConverterApp:
    """
    A modern GUI application for converting images between multiple formats.
    Built with CustomTkinter for rounded corners and contemporary styling.
    Supports: PNG, JPEG, WEBP, GIF, BMP, TIFF, SVG (if Cairo is installed)
    """
    
    RASTER_FORMATS = ['PNG', 'JPEG', 'WEBP', 'GIF', 'BMP', 'TIFF']
    SUPPORTED_FORMATS = RASTER_FORMATS + (['SVG'] if SVG_SUPPORT else [])
    
    # Funny status messages to display during conversion
    THINKING_MESSAGES = [
        "🎨 Teaching pixels new tricks...",
        "🖼️ Reshaping reality, one pixel at a time...",
        "🌈 Mixing color palettes...",
        "🔧 Calibrating the image matrix...",
        "✨ Sprinkling format magic...",
        "🎯 Aligning pixels with precision...",
        "🧙 Casting image transformation spell...",
        "🎪 Juggling color channels...",
        "🔬 Analyzing pixel DNA...",
        "🎁 Gift-wrapping your images...",
        "☕ Brewing a fresh batch of pixels...",
        "🎲 Rolling for format compatibility...",
        "🧪 Mixing image potions...",
        "📐 Measuring twice, converting once...",
        "🎻 Orchestrating the pixel symphony...",
        "🌟 Adding a sprinkle of stardust...",
        "🔥 Turning up the conversion heat...",
        "🧊 Keeping pixels cool under pressure...",
        "🎯 Zeroing in on perfection...",
        "🛸 Beaming pixels to their new format...",
        "🤖 Asking AI nicely to help...",
        "🎩 Pulling formats out of a hat...",
        "🧲 Magnetically aligning pixels...",
        "🌊 Riding the compression wave...",
        "🔭 Searching for the perfect pixel...",
        "🎯 Playing darts with color values...",
        "🧩 Solving the image puzzle...",
        "🎨 Bob Ross-ing these pixels...",
        "🏋️ Heavy lifting in progress...",
        "🎹 Composing a visual symphony...",
        "🧬 Splicing image genes...",
        "🌪️ Tornado of transformation...",
        "🎡 Taking pixels for a spin...",
        "🔐 Unlocking image potential...",
        "🎪 Teaching pixels circus tricks...",
        "🧠 Big brain conversion time...",
        "🎸 Shredding through pixels...",
        "🎭 Pixels auditioning for new roles...",
        "🧁 Baking image goodness...",
        "🎯 Pixel perfect in progress...",
        "🚂 All aboard the convert train...",
        "🎨 Finger painting with data...",
        "🔧 Tightening the loose pixels...",
        "🎵 Finding the right rhythm...",
        "🌙 Working the night shift...",
        "🎪 Image acrobatics underway...",
        "🧪 Experimental conversion phase...",
        "🎭 Drama-free conversion mode...",
        "🚀 Houston, we have liftoff...",
        "🎬 Lights, camera, convert!",
        "🧙 Abracadabra, new format!",
        "🎸 Rock and roll conversion...",
        "🌈 Chasing the perfect rainbow...",
        "🎯 Bullseye optimization...",
        "☕ Coffee break for the CPU...",
        "🎪 Pixel gymnastics routine...",
        "🔮 Reading the format tea leaves...",
        "🧊 Keeping the pixels frosty...",
        "🎹 Tickling the ivories of data...",
        "🌊 Surfing the data stream...",
        "🎨 Painting by numbers (binary)...",
        "🧬 DNA test for your image...",
        "🎭 Standing ovation incoming...",
        "🔧 Fine-tuning the masterpiece...",
        "🎵 Dropping the bass (and treble)...",
        "🚂 Choo choo! Convert express!",
        "🎪 Taming wild pixels...",
        "🧠 Neurons firing on all cylinders...",
        "🌟 Making image magic...",
        "🎬 Director's cut in progress...",
        "🎸 This one goes to eleven...",
        "🧁 The secret ingredient is love...",
        "🔮 The spirits say... almost done...",
        "🎯 Sniper-level precision...",
        "🌪️ Controlled chaos mode...",
        "🎹 Mozart would be proud...",
        "🧪 Science is happening...",
        "🎭 Oscar-worthy conversion...",
        "🚀 To infinity and beyond!",
        "🎨 Michelangelo of conversion...",
        "☕ Fueled by caffeine and hope...",
        "🌈 Taste the rainbow of pixels...",
        "🔧 Wrench in hand, ready to go...",
        "🎵 Symphony of compression...",
        "🧙 Gandalf approved conversion...",
        "🎪 Greatest show on earth...",
        "🌊 Making waves in image land...",
        "🎯 Threading the needle...",
        "🧊 Ice cold execution...",
        "🎬 And... action!",
        "🔮 Fortune favors the converted...",
        "🎸 Conversion solo in progress...",
        "🧁 Fresh out of the oven soon...",
    ]
    
    def __init__(self, root):
        self.root = root
        self.root.title("Image Format Converter")
        self.root.geometry("900x900")
        
        # Set minimum window size
        self.root.minsize(850, 850)
        
        self.selected_files = []
        self.output_folder = None
        self.last_input_dir = os.path.expanduser("~/Desktop")
        self.last_output_dir = os.path.expanduser("~/Desktop")
        
        # Background removal option
        self.remove_background = ctk.BooleanVar(value=False)
        
        # Formats that support transparency
        self.TRANSPARENT_FORMATS = ['PNG', 'WEBP', 'GIF', 'TIFF']
        
        # Simulated progress tracking
        self.simulated_progress = 0.0
        self.simulated_progress_running = False
        self.current_file_start_progress = 0.0
        self.current_file_end_progress = 0.0
        
        # Funny message tracking
        self.funny_message_running = False
        self.used_messages = []
        
        self.setup_ui()
    
    def setup_ui(self):
        """Create the modern user interface with CustomTkinter"""
        # Main container with padding
        main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        main_frame.grid(row=0, column=0, sticky="nsew", padx=30, pady=30)
        
        # Configure grid weights for responsiveness
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        main_frame.grid_rowconfigure(6, weight=1)  # Status area should expand
        
        current_row = 0
        
        # Title section
        title_label = ctk.CTkLabel(
            main_frame,
            text="Image Format Converter",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.grid(row=current_row, column=0, columnspan=3, pady=(0, 5), sticky="w")
        current_row += 1
        
        subtitle_label = ctk.CTkLabel(
            main_frame,
            text="Convert images between PNG, JPEG, WEBP, GIF, BMP, TIFF" + 
                 (" & SVG" if SVG_SUPPORT else ""),
            font=ctk.CTkFont(size=13),
            text_color=("gray60", "gray60")
        )
        subtitle_label.grid(row=current_row, column=0, columnspan=3, pady=(0, 20), sticky="w")
        current_row += 1
        
        # Three cards side by side
        cards_row = current_row
        
        # Set uniform column weights to prevent resizing when content changes
        main_frame.grid_columnconfigure(0, weight=1, uniform="cards")
        main_frame.grid_columnconfigure(1, weight=1, uniform="cards")
        main_frame.grid_columnconfigure(2, weight=1, uniform="cards")
        
        # 1. File Selection Card (Left)
        file_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        file_frame.grid(row=cards_row, column=0, padx=(0, 10), pady=(0, 20), sticky="nsew")
        file_frame.grid_columnconfigure(0, weight=1)
        file_frame.grid_propagate(False)
        file_frame.configure(width=260, height=180)  # Match format card height
        
        file_label = ctk.CTkLabel(
            file_frame,
            text="1. Select Images",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        file_label.grid(row=0, column=0, padx=20, pady=(20, 15), sticky="w")
        
        browse_btn = ctk.CTkButton(
            file_frame,
            text="Browse Files",
            command=self.select_files,
            width=140,
            height=40,
            corner_radius=20,
            font=ctk.CTkFont(size=13),
            fg_color="#2A7AE8",
            hover_color="#1e5fb8"
        )
        browse_btn.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="w")
        
        self.files_label = ctk.CTkLabel(
            file_frame,
            text="No files selected",
            font=ctk.CTkFont(size=11),
            text_color=("gray50", "gray50"),
            wraplength=200
        )
        self.files_label.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="w")
        
        # 2. Format Selection Card (Middle)
        format_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        format_frame.grid(row=cards_row, column=1, padx=5, pady=(0, 20), sticky="nsew")
        format_frame.grid_columnconfigure(0, weight=1)
        format_frame.grid_propagate(False)
        format_frame.configure(width=260, height=180)  # Increased height for checkbox
        
        format_label = ctk.CTkLabel(
            format_frame,
            text="2. Choose Format",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        format_label.grid(row=0, column=0, padx=20, pady=(20, 15), sticky="w")
        
        self.format_var = ctk.StringVar(value='PNG')
        format_dropdown = ctk.CTkComboBox(
            format_frame,
            values=self.SUPPORTED_FORMATS,
            variable=self.format_var,
            width=180,
            height=40,
            corner_radius=20,
            font=ctk.CTkFont(size=13),
            state="readonly",
            button_color="#2A7AE8",
            button_hover_color="#1e5fb8",
            border_color="#2A7AE8"
        )
        format_dropdown.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="w")
        
        # Bind format change to show/hide background removal checkbox
        format_dropdown.configure(command=self.on_format_change)
        
        # Background removal checkbox (initially visible for PNG)
        self.remove_bg_checkbox = ctk.CTkCheckBox(
            format_frame,
            text="Remove background",
            variable=self.remove_background,
            font=ctk.CTkFont(size=12),
            corner_radius=8
        )
        self.remove_bg_checkbox.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="w")
        
        # Update checkbox visibility based on initial format
        self.on_format_change('PNG')
        
        # 3. Output Folder Card (Right)
        output_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        output_frame.grid(row=cards_row, column=2, padx=(10, 0), pady=(0, 20), sticky="nsew")
        output_frame.grid_columnconfigure(0, weight=1)
        output_frame.grid_propagate(False)
        output_frame.configure(width=260, height=180)  # Match format card height
        
        output_label = ctk.CTkLabel(
            output_frame,
            text="3. Output Folder",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        output_label.grid(row=0, column=0, padx=20, pady=(20, 15), sticky="w")
        
        folder_btn = ctk.CTkButton(
            output_frame,
            text="Browse Folder",
            command=self.select_output_folder,
            width=140,
            height=40,
            corner_radius=20,
            font=ctk.CTkFont(size=13),
            fg_color="#2A7AE8",
            hover_color="#1e5fb8"
        )
        folder_btn.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="w")
        
        # Output folder status with indicator
        output_status_frame = ctk.CTkFrame(output_frame, fg_color="transparent")
        output_status_frame.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="w")
        
        self.output_status_indicator = ctk.CTkLabel(
            output_status_frame,
            text="○",
            font=ctk.CTkFont(size=14),
            text_color=("gray60", "gray60")
        )
        self.output_status_indicator.grid(row=0, column=0, padx=(0, 5), sticky="w")
        
        self.output_label = ctk.CTkLabel(
            output_status_frame,
            text="Same as source of image(s)",
            font=ctk.CTkFont(size=11),
            text_color=("gray60", "gray60"),
            wraplength=180
        )
        self.output_label.grid(row=0, column=1, sticky="w")
        
        current_row += 1  # Move past cards row
        
        # Store row numbers for dynamic placement
        self.status_label_row = current_row
        self.convert_button_row = current_row + 1
        self.progress_row = current_row + 2
        self.status_row = current_row + 3
        
        # Status label for "Converting X of Y..." - ABOVE the button
        self.progress_label = ctk.CTkLabel(
            main_frame,
            text="",
            font=ctk.CTkFont(size=13),
            text_color=("gray60", "gray60")
        )
        self.progress_label.grid(row=self.status_label_row, column=0, columnspan=3, pady=(5, 5))
        
        # Convert Button - Large and prominent
        self.convert_btn = ctk.CTkButton(
            main_frame,
            text="Convert Images",
            command=self.start_conversion,
            width=240,
            height=50,
            corner_radius=25,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#2A7AE8",
            hover_color="#1e5fb8",
            bg_color="transparent"
        )
        self.convert_btn.grid(row=self.convert_button_row, column=0, columnspan=3, pady=(5, 15))
        
        # Store original button text for animation
        self.original_btn_text = "Convert Images"
        self.animation_running = False
        self.animation_frame = 0
        
        # Progress Bar (below convert button) - hidden when not in use
        self.progress_bar = ctk.CTkProgressBar(
            main_frame, 
            width=400, 
            height=18,
            progress_color="#2A7AE8",
            fg_color=("gray70", "gray30"),
            border_width=0,
            corner_radius=9
        )
        self.progress_bar.grid(row=self.progress_row, column=0, columnspan=3, pady=(0, 15))
        self.progress_bar.set(0)
        # Hide progress bar initially
        self.progress_bar.grid_remove()
        
        # Status Section (below progress bar)
        self.status_frame = ctk.CTkFrame(main_frame, corner_radius=15)
        self.status_frame.grid(row=self.status_row, column=0, columnspan=3, sticky="nsew", pady=(0, 0))
        self.status_frame.grid_columnconfigure(0, weight=1)
        self.status_frame.grid_rowconfigure(1, weight=1)
        
        status_label = ctk.CTkLabel(
            self.status_frame,
            text="Conversion Status",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        status_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Status text area with CustomTkinter
        self.status_text = ctk.CTkTextbox(
            self.status_frame,
            height=200,
            corner_radius=10,
            font=ctk.CTkFont(family="SF Mono" if sys.platform == 'darwin' else "Consolas", size=12),
            wrap="word",
            activate_scrollbars=True
        )
        self.status_text.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
    
    def select_files(self):
        """Open file dialog to select images"""
        # Build filetypes list based on SVG support
        all_extensions = '*.png *.jpg *.jpeg *.webp *.gif *.bmp *.tiff *.tif'
        if SVG_SUPPORT:
            all_extensions += ' *.svg'
        
        filetypes = [
            ('All supported images', all_extensions),
            ('PNG files', '*.png'),
            ('JPEG files', '*.jpg *.jpeg'),
            ('WEBP files', '*.webp'),
            ('GIF files', '*.gif'),
            ('BMP files', '*.bmp'),
            ('TIFF files', '*.tiff *.tif'),
        ]
        
        if SVG_SUPPORT:
            filetypes.append(('SVG files', '*.svg'))
        
        filetypes.append(('All files', '*.*'))
        filetypes = tuple(filetypes)
        
        files = filedialog.askopenfilenames(
            title='Select images to convert',
            filetypes=filetypes,
            initialdir=self.last_input_dir
        )
        
        if files:
            self.selected_files = list(files)
            # Update last used directory
            if self.selected_files:
                self.last_input_dir = os.path.dirname(self.selected_files[0])
            
            count = len(self.selected_files)
            self.files_label.configure(
                text=f"✓ {count} file{'s' if count > 1 else ''} selected",
                text_color=("#2ecc71", "#2ecc71")
            )
            
            # Update output folder indicator to green (source is now known)
            # Only update if no custom output folder has been selected
            if not self.output_folder:
                self.output_status_indicator.configure(text="✓", text_color="#2ecc71")
                self.output_label.configure(text_color="#2ecc71")
            
            self.log_status(f"Selected {count} file(s) for conversion")
    
    def on_format_change(self, choice):
        """Show/hide background removal checkbox based on format selection"""
        if choice in self.TRANSPARENT_FORMATS:
            self.remove_bg_checkbox.grid()
        else:
            self.remove_bg_checkbox.grid_remove()
            # Uncheck if format doesn't support transparency
            self.remove_background.set(False)
    
    def get_display_path(self, full_path):
        """Convert full path to display-friendly format"""
        if not full_path:
            return ""
        
        path_obj = Path(full_path)
        
        # Get user's home directory
        home_dir = Path.home()
        
        try:
            # If path is in user's home directory, show relative to common folders
            if path_obj.is_relative_to(home_dir):
                rel_to_home = path_obj.relative_to(home_dir)
                parts = rel_to_home.parts
                
                # If it's directly in a common folder like Desktop, Documents, etc.
                if len(parts) > 0 and parts[0] in ['Desktop', 'Documents', 'Downloads', 'Pictures']:
                    return f".../{parts[0]}"
                
        except (ValueError, AttributeError):
            pass
        
        # Otherwise show just the folder name with ellipsis
        folder_name = path_obj.name
        return f".../{folder_name}"
    
    def select_output_folder(self):
        """Open folder dialog to select output directory"""
        folder = filedialog.askdirectory(
            title='Select output folder',
            initialdir=self.last_output_dir
        )
        
        if folder:
            self.output_folder = folder
            self.last_output_dir = folder  # Update last used directory
            
            # Get privacy-friendly display path
            display_path = self.get_display_path(folder)
            
            # Update indicator to checkmark and make text green
            self.output_status_indicator.configure(text="✓", text_color="#2ecc71")
            self.output_label.configure(
                text=display_path,
                text_color="#2ecc71"
            )
            self.log_status(f"Output folder: {folder}")
    
    def log_status(self, message):
        """Add a message to the status text area"""
        self.status_text.insert("end", message + '\n')
        self.status_text.see("end")
        self.root.update_idletasks()
    
    def start_button_animation(self):
        """Start the spinning animation on the convert button"""
        self.animation_running = True
        self.animation_frame = 0
        self.animate_button()
    
    def stop_button_animation(self):
        """Stop the spinning animation and restore button text"""
        self.animation_running = False
        self.convert_btn.configure(text=self.original_btn_text)
    
    def animate_button(self):
        """Animate the button with a spinning indicator"""
        if not self.animation_running:
            return
        
        # Spinning characters
        spinners = ["◐", "◓", "◑", "◒"]
        spinner = spinners[self.animation_frame % len(spinners)]
        self.convert_btn.configure(text=f"{spinner}  Converting...  {spinner}")
        
        self.animation_frame += 1
        # Schedule next frame (100ms = 10fps animation)
        self.root.after(100, self.animate_button)
    
    def start_conversion(self):
        """Start the conversion process in a separate thread"""
        if not self.selected_files:
            messagebox.showwarning("No Files", "Please select at least one image file to convert.")
            return
        
        # Disable convert button during conversion and start animation
        self.convert_btn.configure(state="disabled")
        self.start_button_animation()
        
        # Clear previous status
        self.status_text.delete("0.0", "end")
        
        # Run conversion in separate thread to keep UI responsive
        thread = threading.Thread(target=self.convert_images, daemon=True)
        thread.start()
    
    def convert_images(self):
        """Convert all selected images to the target format"""
        target_format = self.format_var.get()
        success_count = 0
        total = len(self.selected_files)
        
        # Reset and activate progress bar
        self.progress_bar.set(0)
        self.simulated_progress = 0.0
        # Show the progress bar
        self.progress_bar.grid()
        self.progress_bar.configure(progress_color="#2A7AE8")
        
        # Reset funny messages
        self.used_messages = []
        
        self.log_status(f"Starting conversion to {target_format}...\n")
        self.log_status("=" * 60)
        
        # Start funny messages once at the beginning (not per image)
        self.start_funny_messages()
        
        for index, file_path in enumerate(self.selected_files, 1):
            try:
                # Calculate progress range for this file
                self.current_file_start_progress = (index - 1) / total
                self.current_file_end_progress = index / total
                self.simulated_progress = self.current_file_start_progress
                
                self.progress_label.configure(text=f"Converting {index} of {total}...")
                self.root.update_idletasks()
                
                # Start simulated progress animation
                self.start_simulated_progress()
                
                result = self.convert_single_image(file_path, target_format)
                
                # Stop simulated progress
                self.stop_simulated_progress()
                
                if result:
                    self.log_status(f"✓ {Path(file_path).name} → {Path(result).name}")
                    success_count += 1
                    # Snap to actual completion for this file
                    self.progress_bar.set(self.current_file_end_progress)
                    self.root.update_idletasks()
            except Exception as e:
                self.stop_simulated_progress()
                self.log_status(f"✗ {Path(file_path).name}: {str(e)}")
                # Still advance progress even on failure
                self.progress_bar.set(index / total)
                self.root.update_idletasks()
        
        # Stop funny messages at the end
        self.stop_funny_messages()
        
        # Complete progress bar
        self.progress_bar.set(1.0)
        self.progress_label.configure(text="✓ Complete!")
        
        # Stop button animation and re-enable
        self.stop_button_animation()
        self.convert_btn.configure(state="normal")
        
        # Summary
        self.log_status("=" * 60)
        self.log_status(f"🎉 Conversion complete: {success_count}/{total} successful")
        
        if success_count > 0:
            messagebox.showinfo("Success", 
                              f"Successfully converted {success_count}/{total} image(s)!")
        
        # Reset progress after a delay
        def reset_progress():
            self.progress_label.configure(text="")
            self.progress_bar.set(0)
            # Hide progress bar when not in use
            self.progress_bar.grid_remove()
        
        self.root.after(3000, reset_progress)
    
    def start_simulated_progress(self):
        """Start the simulated progress animation"""
        self.simulated_progress_running = True
        self.animate_simulated_progress()
    
    def stop_simulated_progress(self):
        """Stop the simulated progress animation"""
        self.simulated_progress_running = False
    
    def animate_simulated_progress(self):
        """Gradually fill progress bar to simulate conversion progress"""
        if not self.simulated_progress_running:
            return
        
        # Calculate how much of this file's range we can fill (stop at 90% to leave room for completion)
        max_progress = self.current_file_start_progress + (self.current_file_end_progress - self.current_file_start_progress) * 0.9
        
        if self.simulated_progress < max_progress:
            # Increment progress slowly (smaller increments = smoother animation)
            increment = (self.current_file_end_progress - self.current_file_start_progress) * 0.02
            self.simulated_progress = min(self.simulated_progress + increment, max_progress)
            self.progress_bar.set(self.simulated_progress)
            self.root.update_idletasks()
        
        # Schedule next frame (150ms intervals)
        if self.simulated_progress_running:
            self.root.after(150, self.animate_simulated_progress)
    
    def start_funny_messages(self):
        """Start displaying funny status messages"""
        self.funny_message_running = True
        self.show_funny_message()
    
    def stop_funny_messages(self):
        """Stop displaying funny status messages"""
        self.funny_message_running = False
    
    def get_random_message(self):
        """Get a random message that hasn't been used recently"""
        available = [m for m in self.THINKING_MESSAGES if m not in self.used_messages]
        if not available:
            # Reset if we've used all messages
            self.used_messages = []
            available = self.THINKING_MESSAGES.copy()
        
        message = random.choice(available)
        self.used_messages.append(message)
        # Keep only last 10 used messages to allow reuse eventually
        if len(self.used_messages) > 10:
            self.used_messages.pop(0)
        return message
    
    def show_funny_message(self):
        """Display a funny message in the status area"""
        if not self.funny_message_running:
            return
        
        message = self.get_random_message()
        self.log_status(f"  {message}")
        
        # Show a new message every 8-10 seconds (randomized for natural feel)
        delay = random.randint(8000, 10000)
        if self.funny_message_running:
            self.root.after(delay, self.show_funny_message)
    
    def convert_single_image(self, input_path, target_format):
        """Convert a single image file"""
        input_path = Path(input_path)
        source_format = input_path.suffix.upper().replace('.', '')
        
        # Determine output path
        if self.output_folder:
            output_dir = Path(self.output_folder)
        else:
            output_dir = input_path.parent
        
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Create output filename
        output_name = input_path.stem + '.' + target_format.lower()
        output_path = output_dir / output_name
        
        # Check if background removal is requested
        remove_bg = self.remove_background.get() and target_format in self.TRANSPARENT_FORMATS
        
        # Handle SVG separately
        if source_format == 'SVG':
            return self.convert_from_svg(input_path, output_path, target_format, remove_bg)
        elif target_format == 'SVG':
            raise ValueError("Converting raster images to SVG is not supported. SVG is a vector format.")
        else:
            return self.convert_raster(input_path, output_path, target_format, remove_bg)
    
    def convert_from_svg(self, input_path, output_path, target_format, remove_bg=False):
        """Convert SVG to a raster format"""
        if not SVG_SUPPORT:
            raise RuntimeError("SVG support is not available. Please install cairo library:\n"
                             "  macOS: brew install cairo\n"
                             "  Ubuntu: sudo apt-get install libcairo2\n"
                             "  Windows: Download from cairographics.org")
        
        if target_format == 'SVG':
            # Just copy the file
            import shutil
            shutil.copy2(input_path, output_path)
            return str(output_path)
        
        # Convert SVG to PNG first using cairosvg
        import io
        png_data = cairosvg.svg2png(url=str(input_path))
        image = Image.open(io.BytesIO(png_data))
        
        # Apply background removal if requested
        if remove_bg:
            image = self.remove_background_from_image(image)
        
        # If target is not PNG, convert again
        if target_format == 'JPEG':
            # JPEG doesn't support transparency, convert RGBA to RGB
            if image.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', image.size, (255, 255, 255))
                if image.mode == 'P':
                    image = image.convert('RGBA')
                background.paste(image, mask=image.split()[-1] if image.mode == 'RGBA' else None)
                image = background
            image.save(output_path, 'JPEG', quality=95)
        else:
            image.save(output_path, target_format)
        
        return str(output_path)
    
    def remove_background_from_image(self, image):
        """Remove white/light background from image, making it transparent"""
        # Convert to RGBA if not already
        if image.mode != 'RGBA':
            image = image.convert('RGBA')
        
        # Threshold: pixels brighter than this will be made transparent
        # Adjust threshold (0-255) - higher values remove more background
        threshold = 240  # Remove very light/white backgrounds
        
        # Get image data
        data = image.getdata()
        
        # Create new image data with transparency
        new_data = []
        for item in data:
            # Calculate brightness (average of RGB values)
            brightness = (item[0] + item[1] + item[2]) / 3
            
            # If pixel is bright (background), make it transparent
            if brightness >= threshold:
                new_data.append((item[0], item[1], item[2], 0))  # Transparent
            else:
                new_data.append((item[0], item[1], item[2], 255))  # Keep original with full opacity
        
        # Create new image with updated alpha channel
        result = Image.new('RGBA', image.size)
        result.putdata(new_data)
        
        return result
    
    def convert_raster(self, input_path, output_path, target_format, remove_bg=False):
        """Convert between raster formats"""
        image = Image.open(input_path)
        
        # Apply background removal if requested
        if remove_bg:
            image = self.remove_background_from_image(image)
        
        # Special handling for JPEG (no transparency)
        if target_format == 'JPEG':
            if image.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', image.size, (255, 255, 255))
                if image.mode == 'P':
                    image = image.convert('RGBA')
                if image.mode in ('RGBA', 'LA'):
                    background.paste(image, mask=image.split()[-1])
                else:
                    background.paste(image)
                image = background
            elif image.mode != 'RGB':
                image = image.convert('RGB')
            image.save(output_path, 'JPEG', quality=95)
        else:
            # For other formats, let Pillow handle it
            if target_format == 'WEBP':
                image.save(output_path, 'WEBP', quality=95)
            else:
                image.save(output_path, target_format)
        
        return str(output_path)

def main():
    """Main entry point for the application"""
    root = ctk.CTk()
    app = ImageConverterApp(root)
    
    # Bring window to front and focus it (especially important on macOS)
    root.lift()
    root.attributes('-topmost', True)
    root.after_idle(root.attributes, '-topmost', False)
    root.focus_force()
    
    root.mainloop()

if __name__ == "__main__":
    main()
