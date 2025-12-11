#!/usr/bin/env python3
"""
File Copying Program - Python Implementation (POSIX API)
Lab 1: Operating Systems Course
Author: mit/ur188810/16

This program implements file copying using POSIX system calls through Python os module:
- os.open(), os.read(), os.write(), os.close()
- Comprehensive error handling
- User input validation
- Buffer management optimization
"""

import os
import sys
import stat
import errno
from typing import Tuple, Optional

class FileCopier:
    # Buffer size: 4KB is optimal for most systems
    BUFFER_SIZE = 4096
    
    @staticmethod
    def print_error(operation: str, error_code: int) -> None:
        """Print formatted error message with errno details."""
        error_msg = os.strerror(error_code)
        print(f"Error during {operation}: {error_msg} (errno: {error_code})", 
              file=sys.stderr)
    
    @staticmethod
    def check_file_exists(filename: str) -> bool:
        """Check if a file exists and is accessible."""
        try:
            return os.path.exists(filename) and os.access(filename, os.R_OK)
        except OSError:
            return False
    
    @staticmethod
    def get_user_input() -> Tuple[str, str]:
        """Get source and destination file names from user."""
        print("=== File Copying Program (Python POSIX) ===")
        
        # Get source file name
        source_file = input("Enter source file name: ").strip()
        
        # Get destination file name
        dest_file = input("Enter destination file name: ").strip()
        
        return source_file, dest_file
    
    @staticmethod
    def copy_file(source_file: str, dest_file: str) -> int:
        """
        Copy file from source to destination using POSIX system calls.
        
        Returns:
            0 on success, -1 on error
        """
        source_fd = None
        dest_fd = None
        
        try:
            # Check if source file exists
            if not FileCopier.check_file_exists(source_file):
                print(f"Error: Source file '{source_file}' does not exist or is not accessible.",
                      file=sys.stderr)
                return -1
            
            # Open source file for reading
            try:
                source_fd = os.open(source_file, os.O_RDONLY)
            except OSError as e:
                FileCopier.print_error("opening source file", e.errno)
                return -1
            
            # Open destination file for writing (create if doesn't exist)
            try:
                dest_fd = os.open(dest_file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 
                                0o644)  # rw-r--r--
            except OSError as e:
                FileCopier.print_error("creating/opening destination file", e.errno)
                os.close(source_fd)
                return -1
            
            print("Copying file...")
            total_bytes_copied = 0
            
            # Read and write data in chunks
            while True:
                try:
                    # Read data from source file
                    bytes_read = os.read(source_fd, FileCopier.BUFFER_SIZE)
                except OSError as e:
                    FileCopier.print_error("reading from source file", e.errno)
                    return -1
                
                # EOF reached
                if not bytes_read:
                    break
                
                # Write data to destination file
                try:
                    bytes_written = os.write(dest_fd, bytes_read)
                except OSError as e:
                    FileCopier.print_error("writing to destination file", e.errno)
                    return -1
                
                # Check for incomplete write
                if bytes_written != len(bytes_read):
                    print(f"Warning: Incomplete write operation. "
                          f"Expected {len(bytes_read)} bytes, "
                          f"wrote {bytes_written} bytes.", file=sys.stderr)
                
                total_bytes_copied += bytes_written
            
            print("File copied successfully!")
            print(f"Total bytes copied: {total_bytes_copied}")
            
        except Exception as e:
            print(f"Unexpected error: {e}", file=sys.stderr)
            return -1
        
        finally:
            # Clean up file descriptors
            if source_fd is not None:
                try:
                    os.close(source_fd)
                except OSError as e:
                    FileCopier.print_error("closing source file", e.errno)
                    return -1
            
            if dest_fd is not None:
                try:
                    os.close(dest_fd)
                except OSError as e:
                    FileCopier.print_error("closing destination file", e.errno)
                    return -1
        
        return 0
    
    @staticmethod
    def main() -> int:
        """Main function to handle user input and execute file copy."""
        try:
            # Get user input
            source_file, dest_file = FileCopier.get_user_input()
            
            # Validate input
            if not source_file:
                print("Error: Source file name cannot be empty.", file=sys.stderr)
                return 1
            
            if not dest_file:
                print("Error: Destination file name cannot be empty.", file=sys.stderr)
                return 1
            
            # Prevent copying a file to itself
            if source_file == dest_file:
                print("Error: Source and destination files cannot be the same.", file=sys.stderr)
                return 1
            
            # Perform the file copy
            result = FileCopier.copy_file(source_file, dest_file)
            
            if result == 0:
                print("Program completed successfully.")
                return 0
            else:
                print("Program terminated with errors.", file=sys.stderr)
                return 1
                
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.", file=sys.stderr)
            return 1
        except EOFError:
            print("\nInput terminated unexpectedly.", file=sys.stderr)
            return 1
        except Exception as e:
            print(f"Unexpected error in main: {e}", file=sys.stderr)
            return 1

def main():
    """Entry point for the program."""
    return FileCopier.main()

if __name__ == "__main__":
    sys.exit(main())
