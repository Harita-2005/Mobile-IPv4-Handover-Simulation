# MOBILE IPv4 HANDOVER - COLAB GUI FIX


import ipywidgets as widgets
from IPython.display import display, clear_output
import matplotlib.pyplot as plt
import matplotlib.patches as patches


state={"location":"Home Network","coa":"192.168.1.10","registered":True,"fa":"None","step":0}
out=widgets.Output()


def draw_topology():
    with out:
        clear_output(wait=True)
        fig,ax=plt.subplots(figsize=(13,7))
        ax.set_xlim(0,14)
        ax.set_ylim(0,9)
        ax.axis("off")
        home=patches.Rectangle((0.5,1),3.5,6.5,facecolor="#E3F2FD",edgecolor="#1565C0",linewidth=2)
        ax.add_patch(home)
        ax.text(2.25,7.15,"HOME NETWORK",ha="center",fontsize=13,fontweight="bold")
        ax.text(2.25,6.75,"192.168.1.0/24",ha="center",fontsize=9)


        f1=patches.Rectangle((5.0,1),3.5,6.5,facecolor="#FFF3E0",edgecolor="#EF6C00",linewidth=2)
        ax.add_patch(f1)
        ax.text(6.75,7.15,"FOREIGN NETWORK 1",ha="center",fontsize=12,fontweight="bold")
        ax.text(6.75,6.75,"10.0.1.0/24",ha="center",fontsize=9)


        f2=patches.Rectangle((9.5,1),3.5,6.5,facecolor="#F3E5F5",edgecolor="#6A1B9A",linewidth=2)
        ax.add_patch(f2)
        ax.text(11.25,7.15,"FOREIGN NETWORK 2",ha="center",fontsize=12,fontweight="bold")
        ax.text(11.25,6.75,"10.0.2.0/24",ha="center",fontsize=9)




        ax.add_patch(patches.FancyBboxPatch((1.25,4.7),2.0,1.0,boxstyle="round,pad=0.08",facecolor="white",edgecolor="#1565C0",linewidth=2))
        ax.text(2.25,5.2,"HOME AGENT\n192.168.1.1",ha="center",va="center",fontsize=10,fontweight="bold")



        ax.add_patch(patches.FancyBboxPatch((5.75,4.7),2.0,1.0,boxstyle="round,pad=0.08",facecolor="white",edgecolor="#EF6C00",linewidth=2))
        ax.text(6.75,5.2,"FOREIGN AGENT 1\n10.0.1.1",ha="center",va="center",fontsize=9,fontweight="bold")



        ax.add_patch(patches.FancyBboxPatch((10.25,4.7),2.0,1.0,boxstyle="round,pad=0.08",facecolor="white",edgecolor="#6A1B9A",linewidth=2))
        ax.text(11.25,5.2,"FOREIGN AGENT 2\n10.0.2.1",ha="center",va="center",fontsize=9,fontweight="bold")


        if state["location"]=="Home Network":
            x,y=2.25,2.4
            coa="Home Address\n192.168.1.10"
        elif state["location"]=="Foreign Network 1":
            x,y=6.75,2.4
            coa="CoA\n10.0.1.10"
        else:
            x,y=11.25,2.4
            coa="CoA\n10.0.2.10"


        ax.add_patch(patches.FancyBboxPatch((x-1.0,y-0.5),2.0,1.0,boxstyle="round,pad=0.08",facecolor="white",edgecolor="#2E7D32",linewidth=3))
        ax.text(x,y,"MOBILE NODE\n(MN)",ha="center",va="center",fontsize=9,fontweight="bold")
        ax.text(x,y-0.9,coa,ha="center",fontsize=9,fontweight="bold")



        ax.add_patch(patches.FancyBboxPatch((5.1,8.0),3.3,0.6,boxstyle="round,pad=0.05",facecolor="white",edgecolor="#424242",linewidth=2))
        ax.text(6.75,8.3,"TEST NODE / CORRESPONDENT NODE\n172.16.0.10",ha="center",va="center",fontsize=9,fontweight="bold")
        ax.plot([2.25,6.75,11.25],[6.0,6.0,6.0],"--",linewidth=2)
        ax.text(6.75,6.25,"IP NETWORK / INTERNET",ha="center",fontsize=9)


        ax.plot([2.25,2.25],[4.7,2.9],linewidth=2)
        ax.plot([6.75,6.75],[4.7,2.9],linewidth=2)
        ax.plot([11.25,11.25],[4.7,2.9],linewidth=2)


        if state["location"]=="Foreign Network 1":
            ax.annotate("",xy=(6.1,6.5),xytext=(2.8,6.5),arrowprops=dict(arrowstyle="->",linewidth=3,color="#C62828"))
            ax.text(4.45,6.8,"IP-in-IP TUNNEL → CoA",ha="center",fontsize=9,fontweight="bold")
        elif state["location"]=="Foreign Network 2":
            ax.annotate("",xy=(10.7,6.5),xytext=(2.8,6.5),arrowprops=dict(arrowstyle="->",linewidth=3,color="#C62828"))
            ax.text(6.7,6.8,"IP-in-IP TUNNEL → CoA",ha="center",fontsize=9,fontweight="bold")


        status="REGISTERED" if state["registered"] else "NOT REGISTERED"
        ax.text(7,0.3,f"Location: {state['location']}   |   CoA: {state['coa']}   |   Status: {status}",ha="center",fontsize=11,fontweight="bold")
        plt.show()


def log(text):
    with out:
        print(text)


def discovery(b):
    state["location"]="Foreign Network 1"
    state["coa"]="Not assigned"
    state["fa"]="FA1"
    state["registered"]=False
    state["step"]=1
    with out:
        clear_output(wait=True)
        print("="*65)
        print("STEP 1 — AGENT DISCOVERY")
        print("="*65)
        print()
        print("FA1 → MN : Agent Advertisement")
        print()
        print("MN has detected Foreign Network 1.")
        print("Foreign Agent : 10.0.1.1")
        print()
        print("Next: Obtain Care-of Address.")
    draw_topology()


def get_coa(b):
    if state["step"]<1:
        with out:
            clear_output(wait=True)
            print("Please perform Agent Discovery first.")
        return
    state["coa"]="10.0.1.10"
    state["step"]=2
    with out:
        clear_output(wait=True)
        print("="*65)
        print("STEP 2 — CARE-OF ADDRESS")
        print("="*65)
        print()
        print("Mobile Node obtains a Care-of Address.")
        print()
        print("Home Address : 192.168.1.10")
        print("Care-of Address : 10.0.1.10")
        print("Foreign Agent : 10.0.1.1")
        print()
        print("The Home Address does NOT change.")
    draw_topology()


def register(b):
    if state["step"]<2:
        with out:
            clear_output(wait=True)
            print("Please obtain the Care-of Address first.")
        return
    state["registered"]=True
    state["step"]=3
    with out:
        clear_output(wait=True)
        print("="*65)
        print("STEP 3 — MOBILE IPv4 REGISTRATION")
        print("="*65)
        print()
        print("MN → FA1")
        print("       Registration Request")
        print()
        print("FA1 → HA")
        print("       Registration Request")
        print()
        print("HA")
        print("       Creates mobility binding")
        print("       192.168.1.10 → 10.0.1.10")
        print()
        print("HA → FA1")
        print("       Registration Reply")
        print()
        print("FA1 → MN")
        print("       Registration Reply")
        print()

        print("✓ Registration Successful")
    draw_topology()


def send_data(b):
    if not state["registered"]:
        with out:
            clear_output(wait=True)
            print("MN is not registered.")
            print("Complete registration first.")
        return
    with out:
        clear_output(wait=True)
        print("="*65)
        print("STEP 4 — PACKET FORWARDING")
        print("="*65)
        print()
        print("TEST NODE / CN")
        print("         ↓")
        print("HOME AGENT")
        print("         ↓")
        print("IP-in-IP TUNNEL")
        print("         ↓")
        print("FOREIGN AGENT 1")
        print("         ↓")
        print("MOBILE NODE")
        print()
        print("Destination:")
        print("192.168.1.10")
        print()

        print("✓ Packet delivered through the tunnel.")
    draw_topology()


def handover(b):
    if state["step"]<3:
        with out:
            clear_output(wait=True)
            print("Complete registration in Foreign Network 1 first.")
        return
    state["location"]="Foreign Network 2"
    state["coa"]="10.0.2.10"
    state["fa"]="FA2"
    state["registered"]=True
    state["step"]=4
    with out:
        clear_output(wait=True)
        print("="*65)
        print("STEP 5 — HANDOVER")
        print("="*65)
        print()
        print("MN moves:")
        print()
        print("Foreign Network 1")
        print("CoA = 10.0.1.10")
        print()
        print("             ↓")
        print("          HANDOVER")
        print("             ↓")
        print()
        print("Foreign Network 2")
        print("CoA = 10.0.2.10")
        print()
        print("New Registration:")
        print()
        print("MN → FA2")
        print("       Registration Request")
        print()
        print("FA2 → HA")
        print("       Registration Request")
        print()
        print("HA updates mobility binding:")
        print("192.168.1.10 → 10.0.2.10")
        print()
        print("HA → FA2 → MN")
        print("       Registration Reply")
        print()

        print("✓ Handover Completed")
    draw_topology()


def process_flow(b):
    with out:
        clear_output(wait=True)
        print("="*65)
        print("MOBILE IPv4 HANDOVER — PROCESS FLOW")
        print("="*65)
        print()
        print("START")
        print("   ↓")
        print("MN detects Foreign Agent Advertisement")
        print("   ↓")
        print("MN obtains Care-of Address")
        print("   ↓")
        print("MN → FA : Registration Request")
        print("   ↓")
        print("FA → HA : Registration Request")
        print("   ↓")
        print("HA creates Mobility Binding")
        print("Home Address → Care-of Address")
        print("   ↓")
        print("HA → FA : Registration Reply")
        print("   ↓")
        print("FA → MN : Registration Reply")
        print("   ↓")
        print("Registration Complete")
        print("   ↓")
        print("CN sends packet to Home Address")
        print("   ↓")
        print("HA tunnels packet to Care-of Address")
        print("   ↓")
        print("MN moves to another Foreign Network")
        print("   ↓")
        print("New Care-of Address")
        print("   ↓")
        print("Re-registration through new FA")
        print("   ↓")
        print("HA updates Mobility Binding")
        print("   ↓")
        print("HANDOVER COMPLETE")


def result(b):
    with out:
        clear_output(wait=True)
        print("="*70)
        print("FINAL RESULT")
        print("="*70)
        print()
        print("Mobile IPv4 handover procedure completed successfully.")
        print()
        print("Mobile Node Home Address : 192.168.1.10")
        print("Current Foreign Agent     :",state["fa"])
        print("Current Care-of Address   :",state["coa"])
        print()
        print("Mobility Binding:")
        print("192.168.1.10 →",state["coa"])
        print()
        print("Packet path:")
        print("CN → HA → IP-in-IP Tunnel → FA → MN")
        print()

        print("✓ Mobile IPv4 Handover Demonstrated")


def reset(b):
    state["location"]="Home Network"
    state["coa"]="192.168.1.10"
    state["registered"]=True
    state["fa"]="None"
    state["step"]=0
    with out:
        clear_output(wait=True)
        print("="*65)
        print("SIMULATION RESET")
        print("="*65)
        print()
        print("MN is in the Home Network.")
        print("Ready to begin.")
    draw_topology()


btn1=widgets.Button(description="1. Agent Discovery",button_style="info",layout=widgets.Layout(width="180px",height="45px"))
btn2=widgets.Button(description="2. Obtain CoA",button_style="primary",layout=widgets.Layout(width="180px",height="45px"))
btn3=widgets.Button(description="3. Registration",button_style="success",layout=widgets.Layout(width="180px",height="45px"))
btn4=widgets.Button(description="4. Send Data",button_style="info",layout=widgets.Layout(width="180px",height="45px"))
btn5=widgets.Button(description="5. Handover",button_style="warning",layout=widgets.Layout(width="180px",height="45px"))
btn6=widgets.Button(description="Process Flow",button_style="primary",layout=widgets.Layout(width="180px",height="45px"))
btn7=widgets.Button(description="Final Result",button_style="success",layout=widgets.Layout(width="180px",height="45px"))
btn8=widgets.Button(description="Reset",button_style="danger",layout=widgets.Layout(width="180px",height="45px"))


btn1.on_click(discovery)
btn2.on_click(get_coa)
btn3.on_click(register)
btn4.on_click(send_data)
btn5.on_click(handover)
btn6.on_click(process_flow)
btn7.on_click(result)
btn8.on_click(reset)


display(widgets.HTML("""
<div style="background:#1565C0;color:white;padding:18px;border-radius:10px;text-align:center;">
<h2>Mobile IPv4 Handover Simulator</h2>
<p>Communication Technology Laboratory</p>
</div>
"""))
display(widgets.HTML("<h3>Simulation Controls</h3>"))
display(widgets.HBox([btn1,btn2,btn3,btn4]))
display(widgets.HBox([btn5,btn6,btn7,btn8]))
display(widgets.HTML("<h3>Simulation Output</h3>"))
display(out)
draw_topology()
