#10.8 NIoclas Silva
import numpy as np
x=np.array([0.1,0.2,0.3,0.4,0.5])
f=np.array([5.71,7.21,8.07,9.73,10.06]) #datos tablas
sigma=np.array([0.2,0.3,0.2,0.4,0.05])

vander = np.column_stack((np.ones(5)/sigma, x/sigma)) # como los errores son distintos se divide cada dato y fila por sigma
aopt, *_ = np.linalg.lstsq(vander, f/sigma, rcond=None)
print(aopt) 
chi2=sum(((f-(aopt[0]+aopt[1]*x))/sigma)**2)#Bondad del ajuste hay 5 datos y 2 parametros entonces son3 grados de libertad
def chi2cum(x, n): #probabilidad de tener un chi menor a x
    from scipy.special import gammainc
    return gammainc(n/2, x/2)
print(1-chi2cum(chi2,3)) # 1-chi2cum es la probabilidad de tener un chi**2 mayor
#para que el ajuste sea bueno la probabilidad debe ser mayor a 0,001 y como la probabilidad reultante es 0.17211148449266722 enotnces es un buen ajuste
    


# Nota: 7.0
# Base: 1/1; funcionamiento: 4/4; comentarios: 1/1; claridad: 1/1.
