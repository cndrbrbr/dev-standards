using Xunit;
public class IncrementTest
{
    static int Increment(int value) => value + 1;
    [Fact]
    public void AddsOne() => Assert.Equal(3, Increment(2));
}
