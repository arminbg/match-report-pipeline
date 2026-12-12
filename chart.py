import pandas as pd                                                          # tool for reading tables
import matplotlib.pyplot as plt                                              # tool for drawing charts
summary = pd.read_parquet("data/processed/shot_summary_18245.parquet")       # open the saved results
team_colors = {"Liverpool": "#C8102E", "Real Madrid": "#1F4E9C"}             # red for Liverpool, blue for Real Madrid
colors = [team_colors.get(team, "gray") for team in summary["team"]]        # pick the color for each team in the table
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))                       # create two charts side by side
bars1 = ax1.bar(summary["team"], summary["shots"], color=colors)            # left chart: number of shots per team
bars2 = ax2.bar(summary["team"], summary["xg"], color=colors)               # right chart: total xG per team
ax1.set_title("Number of shots")                                            # title for the left chart
ax2.set_title("Total xG (chance quality)")                                  # title for the right chart
for ax in (ax1, ax2):                                                       # apply the same styling to both charts
    ax.spines[["top", "right"]].set_visible(False)                          # remove the top and right borders
    ax.grid(axis="y", alpha=0.3)                                            # add light horizontal grid lines
    ax.set_axisbelow(True)                                                  # keep the grid lines behind the bars
for bar in bars1:                                                           # go through each shot bar
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f"{int(bar.get_height())}", ha="center", va="bottom")  # write the number above it
for bar in bars2:                                                           # go through each xG bar
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height(), f"{bar.get_height():.2f}", ha="center", va="bottom")    # write the value above it
fig.suptitle("Champions League 2018 final: shots and xG by team", fontsize=14, fontweight="bold")  # main title for the whole image
fig.text(0.5, 0.01, "xG = expected goals: the chance that a shot becomes a goal", ha="center", fontsize=9)  # short explanation at the bottom
plt.tight_layout(rect=[0, 0.05, 1, 0.95])                                   # space everything out so nothing overlaps
fig.savefig("xg_by_team.png", dpi=150)                                      # save the image, replacing the old one
print("Saved xg_by_team.png")        
plt.show()
                                       