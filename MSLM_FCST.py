


import numpy as np
def MSLM_FCST(LEAD,data,NELIN,NLEVEL,NSMT,ires,inorm,iSYM,iNL,inEQ,indrandperm):
    """
   
    



















    """
    meandata = data.mean(axis=0)
    DMD = np.center(data)
    stddata = np.std(data, axis=0)

    XT_RES = np.zeros((DMD.shape[0]-1,DMD.shape[1],NLEVEL))
    
    XX = np.zeros((DMD.shape[0]-1,DMD.shape[1],NLEVEL))

    #XX = np.zeros((NE,DMD.shape[1],NLEVEL))

    L = np.zeros((DMD.shape[1],DMD.shape[1],NLEVEL))
    ENL = np.zeros((DMD.shape[1],1))
    F = np.zeros((DMD.shape[1],NLEVEL))
    #RR = np.zeros((DMD.shape[0]-1,2))

    nmax = DMD.shape[1]
    NTT = DMD.shape[0]
    XX[0:NTT-1,:,0] = DMD
    stddata = np.squeeze(np.std(XX[0:NTT-1,:,0], axis=0))

    if inorm == 1:
        XX[0:NTT-1,:,0] = XX[0:NTT-1,:,0]/(np.ones((NTT,1))*stddata)
        
    for nl in range(NLEVEL):
        xt = np.diff(XX[0:NTT-1,:,nl],axis=0)
        NTT = xt.shape[0]
        #regulaar MSM#
        if nl == 1:
            NTE = xt.shape[0]
            # total number of coefficients for the pair: (nmax+2)*2;
            if NELIN == 1:
                for n0 in range(nmax//2):

                    #initialization
                    gsvd = np.zeros((NTE*2,(nmax+2)*2)) 
                    xg = np.zeros((NTE*2,1))
                    bg = np.zeros(((nmax+2)*2,1))


                    nSYM = 2 if iSYM == 1 else 0

                    nNL = 1 if iNL == 1 else 0 #equality for nonlinear part

                    Aeq = np.zeros((nSYM + nNL, (nmax+2)*2))
                    beq = np.zeros((Aeq.shape[0],1))
                    #Aeq.shape, beq.shape

                    if inEQ == 1:
                        Aneq = np.zeros((2, (nmax+2)*2))   
                        bneq = np.zeros((Aneq.shape[0],1))
                    else:
                        Aneq = []
                        bneq = []


                    indk = [2 * n0 - 1, 2 * n0]

                    diag1 = indk[0] + 1
                    off1 = indk[1] + 1

                    diag2 = nmax + 2 + indk[1] + 1
                    off2 = nmax + 2 + indk[0] + 1
                    #diagonal equality condition
                    if iSYM == 1:
                        Aeq[0, diag1] = 1
                        Aeq[0, diag2] = -1
                        #off-diagonal equality condition
                        Aeq[1, off1] = 1
                        Aeq[1, off2] = 1

                    #nonlinear equality condition
                    if iNL == 1:
                        





