"""Fresh follow-up for the higher fivefold count. No observed inputs."""
import model

LOW, HIGH = 100_000_000, 1_000_000_000


def five():
    old = model.LO,model.HI
    try:
        model.LO,model.HI = LOW,HIGH
        return model.summary()['predicted5'][-1]
    finally:
        model.LO,model.HI = old


if __name__=='__main__':
    print(five())
