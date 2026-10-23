public class Entry
{
    public string Date;
    public Entry()
    {
        Date = DateTime.Now.ToString("yyyy-MM-dd HH:mm:ss");
    }
    public void DisplayPrompt()
    {
        // Getting random number     
        Console.WriteLine("Entry time:" + Date);

        // Getting prompt from Prompter class
        Prompter prompt = new Prompter();
        Console.WriteLine(prompt.GetRandomPrompt());
        
    }
}