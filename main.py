from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


load_dotenv()

def main():
    information = """
        Michael Jeffrey Jordan (born February 17, 1963), also known by his initials MJ,[8] is an American businessman and retired professional basketball player who is a minority owner of the Charlotte Hornets of the National Basketball Association (NBA). He played 15 seasons in the NBA between 1984 and 2003, winning six NBA championships with the Chicago Bulls. By acclamation, Michael Jordan is one of the greatest basketball players of all time,[9][10][11] and he was integral in popularizing basketball and the NBA around the world in the 1980s and 1990s.[12] He is one of the world's richest celebrities, with a $3.8 billion net worth as of 2025.[13]

        Jordan played college basketball with the North Carolina Tar Heels. As a freshman, he was a member of the Tar Heels' national championship team in 1982.[5] Jordan joined the Bulls in 1984 as the third overall draft pick[5][14] and emerged as a league star, entertaining crowds with his prolific scoring while gaining a reputation as one of the best defensive players.[15] His leaping ability, demonstrated by performing slam dunks from the free-throw line in Slam Dunk Contests, earned him the nicknames "Air Jordan" and "His Airness".[5] Jordan won his first NBA title with the Bulls in 1991 and followed that with titles in 1992 and 1993, securing a three-peat. Citing physical and mental exhaustion from basketball and superstardom, Jordan abruptly retired before the 1993–94 NBA season to play Minor League Baseball in the Chicago White Sox organization. He returned to the Bulls in 1995 and led them to three more championships in 1996, 1997, and 1998, as well as a then-record 72 regular season wins in the 1995–96 NBA season.[5] Jordan retired for the second time in 1999, then returned for two NBA seasons from 2001 to 2003 as a member of the Washington Wizards.[5][14] He was selected to play for the United States national team during his college and NBA careers, winning four gold medals—at the 1983 Pan American Games, 1984 Summer Olympics, 1992 Tournament of the Americas and 1992 Summer Olympics—while also being undefeated.[16]

        Jordan's individual accolades include six NBA Finals Most Valuable Player (MVP) awards, 10 NBA scoring titles (both all-time records), five NBA MVP awards, 10 All-NBA First Team designations, nine All-Defensive First Team honors, 14 NBA All-Star Game selections, and three NBA All-Star Game MVP awards.[14] He holds the NBA records for career regular season scoring average (30.1 points per game) and career playoff scoring average (33.4 points per game).[17] He is one of only eight players to achieve the basketball Triple Crown. In 1999, Jordan was named the 20th century's greatest North American athlete by ESPN and was second to Babe Ruth on the Associated Press' list of athletes of the century.[5] Jordan was twice inducted into the Naismith Memorial Basketball Hall of Fame, once in 2009 for his individual career,[18] and in 2010 as part of the 1992 United States men's Olympic basketball team ("The Dream Team").[19] The trophy for the NBA Most Valuable Player Award is named in his honor.

        One of the most effectively marketed athletes ever, Jordan made many product endorsements.[12][20] He fueled the success of Nike's Air Jordan sneakers, which were introduced in 1984 and remain popular.[21] Jordan starred as himself in the live-action/animation hybrid film Space Jam (1996) and was the focus of the Emmy-winning documentary series The Last Dance (2020). He became part-owner and head of basketball operations for the Charlotte Hornets (then named the Bobcats) in 2006 and bought a controlling interest in 2010, before selling his majority stake in 2023. Jordan is a co-owner of 23XI Racing in the NASCAR Cup Series. In 2014, he became the first billionaire player in NBA history.[22] In 2016, President Barack Obama awarded Jordan the Presidential Medal of Freedom.[23]
    """

    sumary_template = """
        You are a helpful assistant that summarizes information about a person.
        Please summarize the following information about a person in a concise manner and also give me two interesting facts about them:
        {information}
    """ 

    summary_prompt_template = PromptTemplate(template=sumary_template, input_variables=["information"])

    llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = summary_prompt_template | llm

    response = chain.invoke({"information": information})

    print(response.content)



if __name__ == "__main__":
    main()
