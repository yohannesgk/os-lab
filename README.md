# File Copying Program Documentation

**Course:** Operating Systems
**Lab:** 1 - File Copying Program Implementation
**Author:** mit/ur188810/16
**Grade:** 10 Points

## Overview

This implementation provides robust file copying programs using POSIX APIs in both C++ and Python. Both programs demonstrate fundamental file I/O operations with comprehensive error handling.

## Programs Included

1. **file_copy_cpp.cpp** - C++ implementation using POSIX system calls
2. **file_copy_python.py** - Python implementation using POSIX system calls through os module

## Design Choices and Implementation

### Buffer Size Selection
- **Buffer Size:** 4KB (4096 bytes)
- **Rationale:** This is the optimal buffer size for most modern systems as it aligns with:
  - Standard disk block sizes
  - Page cache sizes
  - Memory management efficiency
  - Balance between memory usage and I/O performance

### Error Handling Strategy

Both implementations include comprehensive error handling:

1. **File Existence Check:** Verify source file exists before attempting operations
2. **System Call Error Handling:** Check return values and handle errno appropriately
3. **Resource Cleanup:** Ensure file descriptors are properly closed even on errors
4. **User Input Validation:** Check for empty filenames and prevent self-copying
5. **Incomplete Write Detection:** Verify all bytes were written successfully

### POSIX API Functions Used

#### C++ Implementation:
- `open()` - Open files with appropriate flags
- `read()` - Read data from file descriptor
- `write()` - Write data to file descriptor
- `close()` - Close file descriptors
- `stat()` - Check file existence
- `errno` - Error number handling

#### Python Implementation:
- `os.open()` - Open files with POSIX flags
- `os.read()` - Read data from file descriptor
- `os.write()` - Write data to file descriptor
- `os.close()` - Close file descriptors
- `os.path.exists()` and `os.access()` - File existence checks

## Compilation and Usage

### C++ Program

**Compilation:**
```bash
g++ -o file_copy_cpp file_copy_cpp.cpp -std=c++11
```

**Execution:**
```bash
./file_copy_cpp
```

**Expected Output:**
```
=== File Copying Program (C++ POSIX) ===
Enter source file name: [user input]
Enter destination file name: [user input]
Copying file...
File copied successfully!
Total bytes copied: [number]
Program completed successfully.
```

### Python Program

**Make executable:**
```bash
chmod +x file_copy_python.py
```

**Execution:**
```bash
./file_copy_python.py
# OR
python3 file_copy_python.py
```

**Expected Output:**
```
=== File Copying Program (Python POSIX) ===
Enter source file name: [user input]
Enter destination file name: [user input]
Copying file...
File copied successfully!
Total bytes copied: [number]
Program completed successfully.
```

## Error Handling Examples

### Common Error Scenarios Handled:

1. **File Not Found:**
   ```
   Error: Source file 'nonexistent.txt' does not exist or is not accessible.
   ```

2. **Permission Denied:**
   ```
   Error during opening source file: Permission denied (errno: 13)
   ```

3. **I/O Errors:**
   ```
   Error during reading from source file: Input/output error (errno: 5)
   ```

4. **Disk Full:**
   ```
   Error during writing to destination file: No space left on device (errno: 28)
   ```

## Key Features

### Robustness:
- Comprehensive error checking at every step
- Proper resource cleanup with try-finally blocks
- Informative error messages with errno details
- Graceful handling of edge cases

### User Experience:
- Clear prompts and progress indication
- Meaningful error messages
- Input validation
- Prevention of common mistakes (self-copying)

### Performance:
- Efficient 4KB buffer size
- Minimal system calls through buffered I/O
- Direct POSIX API usage for optimal performance

## Testing Recommendations

1. **Basic functionality:** Copy text files of various sizes
2. **Error scenarios:** Test with non-existent files, permission issues
3. **Large files:** Test with files larger than buffer size
4. **Binary files:** Test with image, video, or executable files
5. **Edge cases:** Empty files, single-byte files

## Next Steps (Lab 3)

For Lab 3, `strace` to analyze the system calls made by these programs:

```bash
strace -o trace_output.txt ./file_copy_cpp source.txt dest.txt
# OR
strace -o trace_output.txt python3 file_copy_python.py source.txt dest.txt
```

Then analyze the trace to understand:
- System call sequence
- Buffer size impact on call frequency
- Error handling behavior
- Kernel interaction patterns
