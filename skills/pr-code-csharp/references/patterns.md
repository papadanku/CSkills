# C# Code Patterns

Reusable boilerplate patterns with 4-space indentation, Allman braces, and `///` XML documentation comments.

## Resource Disposal (`using`)

```csharp
/// <summary>
/// Reads the full text contents of a file using UTF-8 encoding.
/// </summary>
/// <param name="filePath">Path to the file to read.</param>
/// <returns>The full text contents of the file.</returns>
/// <exception cref="FileNotFoundException">Thrown when <paramref name="filePath"/> does not exist.</exception>
public static string ReadFileText(string filePath)
{
    using (var stream = new FileStream(filePath, FileMode.Open, FileAccess.Read))
    using (var reader = new StreamReader(stream))
    {
        string content = reader.ReadToEnd();
        return content;
    }
}
```

## Safe Path Resolution

```csharp
/// <summary>
/// Resolves the absolute path to the application settings file.
/// </summary>
/// <returns>Absolute path to <c>config/settings.json</c>.</returns>
/// <exception cref="FileNotFoundException">Thrown when the settings file cannot be found.</exception>
public static string GetSettingsPath()
{
    string fullPath = Path.Combine(AppContext.BaseDirectory, "config", "settings.json");

    if (!File.Exists(fullPath))
    {
        throw new FileNotFoundException("Configuration file not found.", fullPath);
    }

    return fullPath;
}
```

## Bounded Parallel Processing

```csharp
/// <summary>
/// Validates a collection of files concurrently with bounded parallelism.
/// </summary>
/// <param name="filePaths">Collection of file paths to validate.</param>
/// <returns>A tuple containing the processed file count and any I/O errors.</returns>
/// <remarks>
/// Reserves one logical processor to keep the host system responsive.
/// </remarks>
public static (int ProcessedCount, ConcurrentBag<string> Errors) ValidateFiles(IEnumerable<string> filePaths)
{
    int processedCount = 0;
    var errors = new ConcurrentBag<string>();

    var parallelOptions = new ParallelOptions
    {
        MaxDegreeOfParallelism = Math.Max(1, Environment.ProcessorCount - 1)
    };

    Parallel.ForEach(filePaths, parallelOptions, filePath =>
    {
        try
        {
            ValidateFile(filePath);
            Interlocked.Increment(ref processedCount);
        }
        catch (IOException exception)
        {
            errors.Add($"{filePath}: {exception.Message}");
        }
    });

    return (processedCount, errors);
}
```

## Structured Operation Result

```csharp
/// <summary>
/// Represents the structured outcome of a file validation operation.
/// </summary>
/// <param name="Success">Indicates whether the operation succeeded.</param>
/// <param name="Header">Short title summarizing the outcome.</param>
/// <param name="Message">Detailed human-readable result message.</param>
public sealed record OperationResult(
    bool Success,
    string Header,
    string Message
);

/// <summary>
/// Creates a successful <see cref="OperationResult"/> for validated files.
/// </summary>
/// <param name="processedCount">Number of files validated successfully.</param>
/// <returns>A populated success result instance.</returns>
public static OperationResult BuildSuccessResult(int processedCount)
{
    return new OperationResult(
        Success: true,
        Header: "Validation Complete",
        Message: $"Validated {processedCount} file(s) without errors."
    );
}
```

## Exception Rethrow

```csharp
/// <summary>
/// Executes work and logs unexpected failures while preserving the stack trace.
/// </summary>
/// <exception cref="InvalidOperationException">Rethrown after logging the failure.</exception>
public static void RunWithLogging()
{
    try
    {
        ExecuteWork();
    }
    catch (InvalidOperationException exception)
    {
        LogError("Work failed unexpectedly.", exception);
        throw;
    }
}
```
