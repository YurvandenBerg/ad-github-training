def likes(team: list) -> str:
    """
    Function that gets a list of names, and returns a string describing the names "Likes this"
    """
    if not team:
        return "no one likes this"
    first_team_member = team[0]
    team_names = first_team_member
    for member in team[1:]:
        team_names += " and " + member
    return f"{team_names} likes this"