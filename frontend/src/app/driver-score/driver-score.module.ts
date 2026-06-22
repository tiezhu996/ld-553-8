import { NgModule } from '@angular/core';
import { RouterModule } from '@angular/router';
import { SharedModule } from '../shared/shared.module';
import { DriverScoreListComponent } from './driver-score-list/driver-score-list.component';

@NgModule({ declarations: [DriverScoreListComponent], imports: [SharedModule, RouterModule.forChild([{ path: '', component: DriverScoreListComponent }])] })
export class DriverScoreModule {}
