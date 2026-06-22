import { Component, OnInit } from '@angular/core';
import { DriverScore } from '../../shared/models/driver-score.model';
import { ApiService } from '../../shared/services/api.service';

@Component({ standalone: false,
  template: `<section class="page"><h1>司机评分</h1><div class="toolbar"><mat-form-field><mat-label>最低分</mat-label><input matInput type="number" [(ngModel)]="minScore" (change)="load()"></mat-form-field><mat-form-field><mat-label>最高分</mat-label><input matInput type="number" [(ngModel)]="maxScore" (change)="load()"></mat-form-field><mat-form-field><mat-label>是否需约谈</mat-label><mat-select [(ngModel)]="needsTalk" (selectionChange)="load()"><mat-option value="">全部</mat-option><mat-option value="true">是</mat-option><mat-option value="false">否</mat-option></mat-select></mat-form-field></div><div class="table-wrap"><table><thead><tr><th>司机</th><th>平均评分</th><th>投诉次数</th><th>综合得分</th><th>状态</th></tr></thead><tbody><tr *ngFor="let s of scores" [class.low-score]="s.comprehensiveScore > 0 && s.comprehensiveScore < 60"><td>{{ s.driverName }}</td><td>{{ s.avgRating || '-' }}</td><td>{{ s.complaintCount }}</td><td [class.red]="s.comprehensiveScore > 0 && s.comprehensiveScore < 60">{{ s.comprehensiveScore || '-' }}</td><td><span *ngIf="s.needsTalk" class="warn-tag">需约谈</span><span *ngIf="!s.needsTalk && s.comprehensiveScore > 0" class="ok-tag">正常</span><span *ngIf="s.comprehensiveScore === 0">无数据</span></td></tr></tbody></table></div></section>`,
  styles: [`.toolbar{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:16px}.toolbar mat-form-field{flex:0 0 160px}.low-score{background:#fff5f3}.red{color:#b33b2e;font-weight:700}.warn-tag{background:#f8e6e1;color:#b33b2e;padding:3px 8px;border-radius:999px;font-size:12px;font-weight:700}.ok-tag{background:#e4f4eb;color:#0e7c59;padding:3px 8px;border-radius:999px;font-size:12px;font-weight:700}`]
})
export class DriverScoreListComponent implements OnInit {
  scores: DriverScore[] = [];
  minScore: number | null = null;
  maxScore: number | null = null;
  needsTalk = '';
  constructor(private api: ApiService) {}
  ngOnInit(): void { this.load(); }
  load(): void {
    const filters: Record<string, string> = {};
    if (this.minScore !== null) filters['minScore'] = String(this.minScore);
    if (this.maxScore !== null) filters['maxScore'] = String(this.maxScore);
    if (this.needsTalk) filters['needsTalk'] = this.needsTalk;
    this.api.listDriverScores(filters).subscribe(scores => this.scores = scores);
  }
}
