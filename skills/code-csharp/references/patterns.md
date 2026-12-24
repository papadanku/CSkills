# C# Code Patterns

Reusable boilerplate patterns with 4-space indentation and Allman braces.

## Resource Disposal (`using`)

```csharp
using (var stream = new FileStream(filePath, FileMode.Open, FileAccess.Read))
using (var reader = new StreamReader(stream))
{
    string content = reader.ReadToEnd();
    return content;
}
```

## Safe Path Resolution

```csharp
string fullPath = Path.Combine(AppContext.BaseDirectory, "config", "settings.json");

if (!File.Exists(fullPath))
{
    throw new FileNotFoundException("Configuration file not found.", fullPath);
}
```

## Bounded Parallel Processing

```csharp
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
```

## Structured Operation Result

```csharp
public sealed record OperationResult(
    bool Success,
    string Header,
    string Message
);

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
try
{
    ExecuteWork();
}
catch (InvalidOperationException exception)
{
    LogError("Work failed unexpectedly.", exception);
    throw;
}
```
