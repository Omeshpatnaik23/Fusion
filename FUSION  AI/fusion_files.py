import os
import shutil
import subprocess
from pathlib import Path

def create_file(filename, content=""):
    """Create a new file
    
    Args:
        filename: Name of the file to create
        content: Optional content for the file
    
    Returns:
        Confirmation message
    """
    try:
        # Create file in current directory
        with open(filename, 'w') as f:
            f.write(content)
        
        return f"Created file '{filename}' successfully."
    except Exception as e:
        return f"Failed to create file: {str(e)}"

def delete_file(filename):
    """Delete a file
    
    Args:
        filename: Name of the file to delete
    
    Returns:
        Confirmation message
    """
    try:
        if os.path.exists(filename):
            os.remove(filename)
            return f"Deleted file '{filename}' successfully."
        else:
            return f"File '{filename}' not found."
    except Exception as e:
        return f"Failed to delete file: {str(e)}"

def list_files(directory="."):
    """List files in a directory
    
    Args:
        directory: Directory path (default: current directory)
    
    Returns:
        List of files
    """
    try:
        if not os.path.exists(directory):
            return f"Directory '{directory}' not found."
        
        files = []
        folders = []
        
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            if os.path.isfile(item_path):
                size = os.path.getsize(item_path)
                files.append(f"{item} ({size} bytes)")
            else:
                folders.append(f"{item}/")
        
        result = f"Contents of '{directory}':\n\n"
        
        if folders:
            result += "Folders:\n"
            for folder in sorted(folders):
                result += f"📁 {folder}\n"
            result += "\n"
        
        if files:
            result += "Files:\n"
            for file in sorted(files):
                result += f"📄 {file}\n"
        
        if not files and not folders:
            result += "Directory is empty."
        
        return result
    except Exception as e:
        return f"Failed to list files: {str(e)}"

def open_file(filename):
    """Open a file with default application
    
    Args:
        filename: Name of the file to open
    
    Returns:
        Confirmation message
    """
    try:
        if os.path.exists(filename):
            # Open file with default application
            os.startfile(filename)
            return f"Opening file '{filename}' with default application."
        else:
            return f"File '{filename}' not found."
    except Exception as e:
        return f"Failed to open file: {str(e)}"

def copy_file(source, destination):
    """Copy a file
    
    Args:
        source: Source file path
        destination: Destination file path
    
    Returns:
        Confirmation message
    """
    try:
        if not os.path.exists(source):
            return f"Source file '{source}' not found."
        
        shutil.copy2(source, destination)
        return f"Copied '{source}' to '{destination}' successfully."
    except Exception as e:
        return f"Failed to copy file: {str(e)}"

def move_file(source, destination):
    """Move a file
    
    Args:
        source: Source file path
        destination: Destination file path
    
    Returns:
        Confirmation message
    """
    try:
        if not os.path.exists(source):
            return f"Source file '{source}' not found."
        
        shutil.move(source, destination)
        return f"Moved '{source}' to '{destination}' successfully."
    except Exception as e:
        return f"Failed to move file: {str(e)}"

def search_files(pattern, directory="."):
    """Search for files by pattern
    
    Args:
        pattern: Search pattern (supports wildcards)
        directory: Directory to search in
    
    Returns:
        List of matching files
    """
    try:
        import glob
        
        search_path = os.path.join(directory, f"*{pattern}*")
        matches = glob.glob(search_path)
        
        if not matches:
            return f"No files found matching '{pattern}' in '{directory}'."
        
        result = f"Files matching '{pattern}':\n\n"
        for match in sorted(matches):
            filename = os.path.basename(match)
            if os.path.isfile(match):
                size = os.path.getsize(match)
                result += f"📄 {filename} ({size} bytes)\n"
            else:
                result += f"📁 {filename}/\n"
        
        return result
    except Exception as e:
        return f"Failed to search files: {str(e)}"