Main Menu  
    Would you Like to play(p), view records(r) or leave(l)?   
        play:   
            expected output: game start   
            output: game start.    
        records:  
            expected output: file read and print total winnings  
            output: record file not tracked properly   
                fixed formatting and changed file mode: runs as intended  
        leave:   
            expected output: game end   
            output: game doesn't end, loops back to menu   
                removed extra = from state change: outputs correct  
    invalid input:   
        tested: swaws   
            expected output: invalid print and loop,   
            output: message prints but does not loop  
                fixed while loop conditions: output now loops  

Betting money  
    How much would you like to bet?  
        valid amount:  
            expected output: bet money and go to hit loop  
            output: as expected  
        under $100:  
            expected output: "you must bet more than $100"  
            output: as expected  
        over max money:  
            expected output: "You cannot bet that much money"  
            output: as expected  


Hit or stand  
    Would you hit to hit or stand?  
        hit:  
            expected output: activate hit_card and loop  
            output: as expected  
        stand:  
            expected output: end loop  
            output: as expected  







    
  
