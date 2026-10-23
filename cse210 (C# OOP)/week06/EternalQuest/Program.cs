class Program
{
    static void Main()
    {
        GoalManager goalManager = new();
        goalManager.Start();

    }
} 

// I added a verification in the SimpleGoal and CheckListGoal Classes. Whenever you register that you've already finished a goal, if you already have done it before, the program won't let you complete it again.