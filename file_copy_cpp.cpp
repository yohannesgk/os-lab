/*
 * File Copying Program - C++ Implementation (POSIX API)
 * Lab 1: Operating Systems Course
 * Author: mit/ur188810/16
 * 
 * This program implements file copying using POSIX system calls:
 * - open(), read(), write(), close()
 * - Comprehensive error handling
 * - User input validation
 * - Buffer management optimization
 */

#include <iostream>
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <cerrno>
#include <cstring>
#include <vector>

class FileCopier {
private:
    static const size_t BUFFER_SIZE = 4096;  // 4KB buffer - optimal for most systems
    
    static void printError(const std::string& operation, int error_code) {
        std::cerr << "Error during " << operation << ": " 
                  << strerror(error_code) << " (errno: " 
                  << error_code << ")" << std::endl;
    }
    
    static bool checkFileExists(const std::string& filename) {
        struct stat buffer;
        return (stat(filename.c_str(), &buffer) == 0);
    }
    
    static void getUserInput(std::string& source, std::string& destination) {
        std::cout << "=== File Copying Program (C++ POSIX) ===" << std::endl;
        
        // Get source file name
        std::cout << "Enter source file name: ";
        std::getline(std::cin, source);
        
        // Get destination file name
        std::cout << "Enter destination file name: ";
        std::getline(std::cin, destination);
    }
    
public:
    static int copyFile(const std::string& source_file, const std::string& dest_file) {
        int source_fd = -1, dest_fd = -1;
        std::vector<char> buffer(BUFFER_SIZE);
        ssize_t bytes_read, bytes_written;
        off_t total_bytes_copied = 0;
        
        try {
            // Check if source file exists
            if (!checkFileExists(source_file)) {
                std::cerr << "Error: Source file '" << source_file 
                          << "' does not exist or is not accessible." << std::endl;
                return -1;
            }
            
            // Open source file for reading
            source_fd = open(source_file.c_str(), O_RDONLY);
            if (source_fd == -1) {
                printError("opening source file", errno);
                return -1;
            }
            
            // Open destination file for writing (create if doesn't exist)
            dest_fd = open(dest_file.c_str(), O_WRONLY | O_CREAT | O_TRUNC, 
                          S_IRUSR | S_IWUSR | S_IRGRP | S_IROTH);
            if (dest_fd == -1) {
                printError("creating/opening destination file", errno);
                close(source_fd);
                return -1;
            }
            
            std::cout << "Copying file..." << std::endl;
            
            // Read and write data in chunks
            while ((bytes_read = read(source_fd, buffer.data(), BUFFER_SIZE)) > 0) {
                if (bytes_read == -1) {
                    printError("reading from source file", errno);
                    close(source_fd);
                    close(dest_fd);
                    return -1;
                }
                
                // Write data to destination file
                bytes_written = write(dest_fd, buffer.data(), bytes_read);
                if (bytes_written == -1) {
                    printError("writing to destination file", errno);
                    close(source_fd);
                    close(dest_fd);
                    return -1;
                }
                
                if (bytes_written != bytes_read) {
                    std::cerr << "Warning: Incomplete write operation. "
                              << "Expected " << bytes_read << " bytes, "
                              << "wrote " << bytes_written << " bytes." << std::endl;
                }
                
                total_bytes_copied += bytes_written;
            }
            
            if (bytes_read == -1) {
                printError("reading from source file", errno);
                close(source_fd);
                close(dest_fd);
                return -1;
            }
            
            std::cout << "File copied successfully!" << std::endl;
            std::cout << "Total bytes copied: " << total_bytes_copied << std::endl;
            
        } catch (const std::exception& e) {
            std::cerr << "Unexpected error: " << e.what() << std::endl;
            return -1;
        } catch (...) {
            std::cerr << "Unknown error occurred during file copying." << std::endl;
            return -1;
        }
        
        // Clean up file descriptors
        if (source_fd != -1 && close(source_fd) == -1) {
            printError("closing source file", errno);
            return -1;
        }
        
        if (dest_fd != -1 && close(dest_fd) == -1) {
            printError("closing destination file", errno);
            return -1;
        }
        
        return 0;
    }
    
    static int main() {
        std::string source_file, dest_file;
        
        // Get user input
        getUserInput(source_file, dest_file);
        
        // Validate input
        if (source_file.empty()) {
            std::cerr << "Error: Source file name cannot be empty." << std::endl;
            return 1;
        }
        
        if (dest_file.empty()) {
            std::cerr << "Error: Destination file name cannot be empty." << std::endl;
            return 1;
        }
        
        // Prevent copying a file to itself
        if (source_file == dest_file) {
            std::cerr << "Error: Source and destination files cannot be the same." << std::endl;
            return 1;
        }
        
        // Perform the file copy
        int result = copyFile(source_file, dest_file);
        
        if (result == 0) {
            std::cout << "Program completed successfully." << std::endl;
            return 0;
        } else {
            std::cout << "Program terminated with errors." << std::endl;
            return 1;
        }
    }
};

// Main function
int main() {
    return FileCopier::main();
}
