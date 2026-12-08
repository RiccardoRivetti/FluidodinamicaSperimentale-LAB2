import numpy as np
import matplotlib.pyplot as plt
import argparse
import pandas as pd

bluepoli1 = "#102C53"
bluepoli2 = "#0BA4FF"
bluepoli3 = "#67B2C6"

def import_data(filename):
    return pd.read_csv(filename)

def plot_wake_velocity_profile(z,v_hw,show_plot):
    fig, ax = plt.subplots()

    ax.plot(v_hw,z,label="Misura sperimentale",marker="s",color=bluepoli1,clip_on=False)

    plt.xlim((12,24))

    ax.set_axisbelow(True)
    plt.grid(True,linestyle="--",alpha=0.4)
    plt.xlabel("$u_{wake}$ [m/s]",fontsize=14)
    plt.ylabel("$z$ [mm]",fontsize=14)
    plt.title("AoA = 10 deg",fontsize=14,loc="right")

    plt.savefig(f"./Figures/wake_profile.png", dpi=300, bbox_inches="tight")
    plt.savefig(f"./Figures/wake_profile.pdf", bbox_inches="tight")

    if show_plot:
        plt.show()

def plot_turbulence_intensity(z,I_u,show_plot):
    fig, ax = plt.subplots()

    ax.plot(I_u*100,z,label="Misura sperimentale",marker="s",color=bluepoli1,clip_on=False)

    ax.set_axisbelow(True)
    plt.grid(True,linestyle="--",alpha=0.4)
    # plt.legend(fontsize=12,loc="upper left")
    plt.xlabel("$I_u$ [%]",fontsize=14)
    plt.ylabel("$z$ [mm]",fontsize=14)
    plt.title("AoA = 10 deg",fontsize=14,loc="right")

    plt.savefig(f"./Figures/turbulence_intensity.png", dpi=300, bbox_inches="tight")
    plt.savefig(f"./Figures/turbulence_intensity.pdf", bbox_inches="tight")

    if show_plot:
        plt.show()

def plot_together(z, v_hw, I_u, show_plot):
    fig, axs = plt.subplots(1, 2, figsize=(8, 8))

    axs[0].plot(v_hw,z,label="Velocità",marker="s",color=bluepoli1,clip_on=False)
    axs[0].set_xlim((15,20))
    axs[0].set_axisbelow(True)
    axs[0].grid(True,linestyle="--",alpha=0.4)
    axs[0].set_xlabel("$u_{wake}$ [m/s]",fontsize=14)
    axs[0].set_ylabel("$z$ [mm]",fontsize=14)
    axs[0].legend(fontsize=12,loc="upper right")

    axs[1].plot(I_u*100,z,label="Intensità turbolenta",marker="s",color=bluepoli2,clip_on=False)
    axs[1].set_xlim((0,5))
    axs[1].set_axisbelow(True)
    axs[1].grid(True,linestyle="--",alpha=0.4)
    axs[1].set_xlabel("$I_u$ [%]",fontsize=14)
    axs[1].set_title("AoA = 10 deg",fontsize=14,loc="right")
    axs[1].yaxis.tick_right()
    axs[1].yaxis.set_label_position("right")
    axs[1].legend(fontsize=12,loc="upper right")

    plt.savefig(f"./Figures/wake_together.png", dpi=300, bbox_inches="tight")
    plt.savefig(f"./Figures/wake_together.pdf", bbox_inches="tight")

    if show_plot:
        plt.show()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input_file", help="Path of the input data file")
    ap.add_argument("--plot", action="store_true", help="Show plots")
    args = ap.parse_args()

    input_file = args.input_file
    show_plot  = args.plot

    # Import data
    DATA = import_data(input_file)

    # Plot wake velocity and turbulence intensity
    plot_wake_velocity_profile(DATA["z"],DATA["v_hw_mean"],show_plot)
    plot_turbulence_intensity(DATA["z"],DATA["I_u"],show_plot)
    plot_together(DATA["z"],DATA["v_hw_mean"], DATA["I_u"], show_plot)

if __name__ == "__main__":
    main()